# The application

XORnado's application is a [Tauri](https://tauri.app) 2 project. Its only screen is the page in `dist/index.html`, which is built from `../src`. The same project can be built for Windows, macOS, Linux, iOS and Android.

## Building for Windows

You need [Rust](https://www.rust-lang.org/tools/install) with the MSVC toolchain and Microsoft's C++ build tools.

```
cd src-tauri
cargo build --release
```

The program is `src-tauri/target/release/xornado.exe`: one file, no installer. It shows the page in Microsoft Edge WebView2, which Windows 11 includes.

## Building for macOS

You need [Rust](https://www.rust-lang.org/tools/install), Apple’s command line tools and the [Tauri command line tool](https://tauri.app).

```
cd src-tauri
cargo tauri build --config mac.json --bundles app,dmg
```

The result is in `src-tauri/target/release/bundle/dmg`.

## Licenses

XORnado's own code is under the PolyForm Strict License 1.0.0, see `../LICENSE`. `THIRD-PARTY-LICENSES.md` lists every package the application is built with and its license.