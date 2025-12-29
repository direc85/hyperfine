# hyperfine for Sailfish OS

With Sailfish SDK, the easiest way to make compiling working is to symlink `rpm` folder to `hyperfine/rpm` and running `sfdk` from the submodule directory instead. Something like this should work:

```
git clone https://github.com/direc85/hyperfine.git
cd hyperfine
git submodule update --init --recursive
cd hyperfine
git checkout -b sfos
cargo vendor > config.toml
ln -s ../rpm rpm
sfdk -c target=SailfishOS-latest-aarch64 build -p
```

# Using hyperfine

For example, compare `ripgrep` to `grep`:

```
$ hyperfine "rg fish /usr/share/fish" --reference "grep -R fish /usr/bin/fish" --export-markdown ~/rg.md
Benchmark 1: grep -R fish /usr/bin/fish
  Time (mean ± σ):     310.2 ms ±   7.1 ms    [User: 290.0 ms, System: 18.9 ms]
  Range (min … max):   301.4 ms … 325.9 ms    10 runs
 
Benchmark 2: rg fish /usr/share/fish
  Time (mean ± σ):      21.2 ms ±   3.4 ms    [User: 30.3 ms, System: 57.1 ms]
  Range (min … max):    16.4 ms …  32.3 ms    37 runs
 
Summary
  grep -R fish /usr/bin/fish ran
   14.61 ± 2.36 times slower than rg fish /usr/share/fish
```

`rg.md` then contains the results:

| Command | Mean [ms] | Min [ms] | Max [ms] | Relative |
|:---|---:|---:|---:|---:|
| `grep -R fish /usr/bin/fish` | 310.2 ± 7.1 | 301.4 | 325.9 | 14.61 ± 2.36 |
| `rg fish /usr/share/fish` | 21.2 ± 3.4 | 16.4 | 32.3 | 1.00 |```
