%ifarch %arm
%define targetdir target/armv7-unknown-linux-gnueabihf/release
%endif
%ifarch aarch64
%define targetdir target/aarch64-unknown-linux-gnu/release
%endif
%ifarch %ix86
%define targetdir target/i686-unknown-linux-gnu/release
%endif
