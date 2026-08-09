
Name: jellium-desktop
Version: 0.0.0
Release: 1%{?dist}
Summary: A Jellyfin Desktop Client

License: GPLv2
Source0: https://github.com/andrewrabert/jellium-desktop/archive/refs/heads/main.tar.gz

BuildRequires: cef
BuildRequires: meson
BuildRequires: ffmpeg-devel
BuildRequires: libplacebo-devel
BuildRequires: libass-devel
BuildRequires: libxkbcommon-x11-devel
BuildRequires: just
BuildRequires: mpv-devel
BuildRequires: cargo
BuildRequires: clang-devel
BuildRequires: patchelf
Requires: cef

BuildArch: x86_64

%description
A rust desktop client for the Jellyfin media server.

%prep
%setup -n jellium-desktop-main
sed -i 's/cef = { version = "=150.0.0"/cef = { version = "=146.6.0"/' src/Cargo.toml
cd src
cargo update -p cef --precise 146.6.0+146.0.11
cargo update -p cef-dll-sys --precise 146.6.0+146.0.11

%build
if [ ! -d $PWD/lib ]; then
	mkdir $PWD/lib
fi

if [ ! -e $PWD/lib/libmpv.so ]; then
	ln -s /usr/lib64/libmpv.so $PWD/lib/libmpv.so
fi

cargo xtask build --cef-path /usr/lib64/cef --external-mpv $PWD --out build

patchelf --set-rpath '$ORIGIN:/usr/lib64/cef' build/jellium-desktop

%install
install -Dm755 build/jellium-desktop "%{buildroot}%{_bindir}/jellium-desktop"

install -Dm644 resources/linux/net.nullsum.JelliumDesktop.svg "%{buildroot}%{_datadir}/icons/hicolor/scalable/apps/net.nullsum.JelliumDesktop.svg"

install -Dm644 resources/linux/net.nullsum.JelliumDesktop.desktop "%{buildroot}%{_datadir}/applications/net.nullsum.JelliumDesktop.desktop"

%files
%license
%{_bindir}/jellium-desktop
%{_datadir}/icons/hicolor/scalable/apps/net.nullsum.JelliumDesktop.svg
%{_datadir}/applications/net.nullsum.JelliumDesktop.desktop
