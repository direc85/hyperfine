Name:           hyperfine
Version:        1.20.0
Release:        0
Summary:        Tool for benchmarking programs and commands in terminal
License:        Apache-2.0 OR MIT
URL:            https://github.com/direc85/hyperfine
Source0:        %{name}-%{version}.tar.xz
Source1:        vendor.tar.xz
Source2:        rust-header.inc
Source3:        rust-env.inc
Patch0:         0001-Fix-tests-on-Sailfish-SDK.patch
BuildRequires:  rust
BuildRequires:  cargo
BuildRequires:  zstd

%include rpm/rust-header.inc

%description
%{summary}.

%prep
%autosetup -p1 -n %{name}-%{version}

%build
%include rpm/rust-env.inc

cargo build -j1 --release --offline --locked

%install
%include rpm/rust-env.inc

mkdir -p %{buildroot}%{_datadir}/bash-completion/completions
mkdir -p %{buildroot}%{_datadir}/fish/vendor_completions.d
mkdir -p %{buildroot}%{_datadir}/zsh/site-functions

# This always rebuilds the final binary. Why?
cargo install --offline --locked --root=%{buildroot}%{_prefix} --path .

rm -vf %{buildroot}/usr/.crates.toml
rm -vf %{buildroot}/usr/.crates2.json

%check
%include rpm/rust-env.inc

cargo test -j1 --offline --locked --no-fail-fast

%files
%license LICENSE-APACHE LICENSE-MIT
%{_bindir}/%{name}
%{_datadir}/bash-completion
%{_datadir}/fish
%{_datadir}/zsh
