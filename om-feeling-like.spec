Summary:	Desktop preset selection tool
Name:		om-feeling-like
Version:	0.2.0
Release:	1
Url:		https://www.openmandriva.org/
Source0:	https://github.com/OpenMandrivaSoftware/om-feeling-like/archive/%{version}/%{name}-%{version}.tar.gz
License:	GPLv3
Group:		Graphical desktop/KDE
BuildRequires:	cmake
BuildRequires:	ninja
BuildRequires:	cmake(Qt6Core)
BuildRequires:	cmake(Qt6Widgets)
Requires:	qt6-qttools-dbus
Requires:	kf6-kconfig
Requires:	kf6-kdbusaddons
Requires:	kde-cli-tools
Requires:	plasma-workspace
Requires:	polkit
Requires:	distro-plasma-config

%description
Desktop preset selection tool.

om-feeling-like configures the Plasma 6 desktop so it behaves
more like another system the user already knows. The macOS presets
use WhiteSur and Latte Dock NG. The Windows presets use Windows
Modern. Ubuntu and Windows 7 keep a layout approximation, because
those global themes are not available for Plasma 6.

%prep
%autosetup -p1
# PREFIX is a CMake compiler-id placeholder. The project falls back to
# CMAKE_INSTALL_PREFIX, which %%cmake already sets.
%cmake -G Ninja

%build
%ninja_build -C build

%install
%ninja_install -C build

%files
%{_bindir}/om-feeling-like
%{_bindir}/om-feeling-like-ui
%{_datadir}/applications/om-feeling-like.desktop
%{_datadir}/om-feeling-like
%{_datadir}/icons/hicolor/scalable/apps/om-feeling-like.svg
