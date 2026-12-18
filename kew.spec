%global debug_package %{nil}
%define _hardened_build 1

Name:           kew
Version:        4.4.5
Release:        1
Summary:        Terminal music player

License:        GPLv2
URL:            https://codeberg.org/ravachol/kew
Source:         %{url}/archive/v%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  pkg-config
BuildRequires:  taglib-devel
BuildRequires:  fftw-devel
BuildRequires:  opus-devel
BuildRequires:  opusfile-devel
BuildRequires:  libvorbis-devel
BuildRequires:  libogg-devel
BuildRequires:  chafa-devel
BuildRequires:  glib2-devel
BuildRequires:  faad2-devel

%description
kew is a terminal music player with a customizable interface, playlist management, and support for various audio formats.

%prep
%autosetup -n %{name}

%build
%make_build

%install
make install DESTDIR=%{buildroot} PREFIX=%{_prefix}

%files
%{_bindir}/kew
%{_datadir}/kew/
%{_datadir}/applications/kew.desktop
%{_datadir}/icons/hicolor/512x512/apps/kew.png
%{_datadir}/locale/es/LC_MESSAGES/kew.mo
%{_datadir}/locale/ru/LC_MESSAGES/kew.mo
%{_datadir}/locale/zh_CN/LC_MESSAGES/
%{_datadir}/locale/ja/LC_MESSAGES/
%{_mandir}/man1/kew.1.gz
%{_mandir}/man5/kew.5.gz
%{_mandir}/man5/kewrc.5.gz
%{_mandir}/man5/kewstaterc.5.gz

%changelog
* Thu Dec 17 2026 PlainKetchup244 - 4.4.5-1
- Update to v4.4.5
* Mon Nov 23 2026 PlainKetchup244 - 4.4.3-1
- Update to v4.4.3
* Fri Nov 06 2026 PlainKetchup244 - 4.4.2-1
- Update to v4.4.2
* Sat Feb 21 2026 Ravachol - 3.7.3-1
* Sun Oct 05 2025 Jules - 3.5.0-1
- Initial RPM release.
