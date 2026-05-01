%bcond_with     bootstrap

%global use_alternatives 1
%global lspp             1

# EN: for compatibility with 3rd party drivers.
%global cups_serverbin %{_exec_prefix}/lib/cups

# RU: В spec исторически используется макрос %%{__python}; для NiceOS используем Python 3.
# EN: The spec historically uses %%{__python}; for NiceOS we use Python 3.
%global __python %{__python3}

#%%global prever rc1
#%%global VERSION %%{version}%%{prever}
%global VERSION %{version}

Name:           cups
Epoch:          1
Version:        2.4.19
Release:        1%{?dist}

Summary:        CUPS printing system
Summary(ru):    Система печати CUPS
License:        Apache-2.0 WITH LLVM-exception AND BSD-3-Clause AND Zlib AND BSD-2-Clause
URL:            https://openprinting.github.io/cups/

# RU: Apple перестала публиковать новые версии в своём GitHub, используем форк OpenPrinting.
# EN: Apple stopped uploading new versions to its GitHub, use the OpenPrinting fork.
Source0:        https://github.com/OpenPrinting/cups/releases/download/v%{VERSION}/cups-%{VERSION}-source.tar.gz
Source1:        cupsprinter.png
Source2:        macros.cups
Source3:        upgrade_get_document.py.in
Source4:        cups.sysusers.conf

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:           NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Patch1:         https://src.fedoraproject.org/rpms/cups/raw/rawhide/f/cups-multilib.patch
Patch2:         https://src.fedoraproject.org/rpms/cups/raw/rawhide/f/cups-banners.patch
Patch3:         https://src.fedoraproject.org/rpms/cups/raw/rawhide/f/cups-no-export-ssllibs.patch
Patch4:         https://src.fedoraproject.org/rpms/cups/raw/rawhide/f/cups-direct-usb.patch
Patch5:         https://src.fedoraproject.org/rpms/cups/raw/rawhide/f/cups-driverd-timeout.patch
Patch6:         https://src.fedoraproject.org/rpms/cups/raw/rawhide/f/cups-usb-paperout.patch
Patch7:         https://src.fedoraproject.org/rpms/cups/raw/rawhide/f/cups-uri-compat.patch
Patch8:         https://src.fedoraproject.org/rpms/cups/raw/rawhide/f/cups-freebind.patch
Patch9:         https://src.fedoraproject.org/rpms/cups/raw/rawhide/f/cups-ipp-multifile.patch
Patch10:        https://src.fedoraproject.org/rpms/cups/raw/rawhide/f/cups-web-devices-timeout.patch
Patch11:        https://src.fedoraproject.org/rpms/cups/raw/rawhide/f/cups-failover-backend.patch
Patch12:        https://src.fedoraproject.org/rpms/cups/raw/rawhide/f/cups-dymo-deviceid.patch
Patch13:        https://src.fedoraproject.org/rpms/cups/raw/rawhide/f/0001-Use-monotonic-time-clock_gettime-for-cups_enum_dests.patch

%if %{lspp}
Patch100:       https://src.fedoraproject.org/rpms/cups/raw/rawhide/f/cups-lspp.patch
%endif

# RU: UPSTREAM PATCHES (starts with 1000)
# EN: UPSTREAM PATCHES (starts with 1000)
Patch1000:      https://src.fedoraproject.org/rpms/cups/raw/rawhide/f/0001-dest.c-Don-t-look-for-user-config-in-cupsGetNamedDes.patch
Patch1001:      https://src.fedoraproject.org/rpms/cups/raw/rawhide/f/0001-Fix-Coverity-discovered-issues.patch
Patch1002:      https://src.fedoraproject.org/rpms/cups/raw/rawhide/f/0001-Fix-make-and-model-whitespace-trimming-Issue-1096.patch
Patch1003:      https://src.fedoraproject.org/rpms/cups/raw/rawhide/f/0001-scheduler-Clean-up-failed-IPP-Everywhere-permanent-q.patch
Patch1004:      https://src.fedoraproject.org/rpms/cups/raw/rawhide/f/0001-tls-gnutls.c-Use-system-crypto-policy-if-available.patch
Patch1005:      https://src.fedoraproject.org/rpms/cups/raw/rawhide/f/0001-Add-NoSystem-SSLOptions-value.patch

BuildRequires:  authselect-libs
BuildRequires:  automake
BuildRequires:  gcc
BuildRequires:  gcc-c++
%if %{with bootstrap}
BuildRequires:  krb5-devel
%endif
BuildRequires:  libacl-devel
BuildRequires:  make
BuildRequires:  openldap-devel
BuildRequires:  pam-devel
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(gnutls)
BuildRequires:  pkgconfig(libsystemd)
BuildRequires:  pkgconfig(libusb-1.0)
BuildRequires:  systemd
BuildRequires:  systemd-rpm-macros
BuildRequires:  zlib-devel

%if %{lspp}
BuildRequires:  audit-libs-devel
BuildRequires:  libselinux-devel
%endif

Recommends:     avahi

Requires:       acl
Requires:       authselect-libs
Requires:       cups-filters
Requires:       dbus
Requires:       systemd
Requires:       %{name}-client%{?_isa} = %{epoch}:%{version}-%{release}
Requires:       %{name}-filesystem = %{epoch}:%{version}-%{release}
Requires:       %{name}-libs%{?_isa} = %{epoch}:%{version}-%{release}

Requires(pre):  systemd
Requires(post): systemd
Requires(preun):  systemd
Requires(postun): systemd
Requires(post): grep, sed

Requires(post): python3

%package client
Summary:        Client utilities for CUPS
Summary(ru):    Клиентские утилиты для CUPS
Requires:       %{name}-libs%{?_isa} = %{epoch}:%{version}-%{release}
%if %{use_alternatives}
Provides:       /usr/bin/cancel
Provides:       /usr/bin/lp
Provides:       /usr/bin/lpq
Provides:       /usr/bin/lpr
Provides:       /usr/bin/lprm
Provides:       /usr/bin/lpstat
Requires:       /usr/sbin/alternatives
%endif
Provides:       lpr

%package devel
Summary:        Developer files for CUPS
Summary(ru):    Файлы разработчика для CUPS
Requires:       %{name}-libs%{?_isa} = %{epoch}:%{version}-%{release}
Requires:       gnutls-devel
Requires:       krb5-devel
Requires:       zlib-devel

%package libs
Summary:        CUPS libraries for application development
Summary(ru):    Библиотеки CUPS для разработки приложений
Requires:       %{name}-filesystem = %{epoch}:%{version}-%{release}

%package filesystem
Summary:        Filesystem layout for CUPS
Summary(ru):    Файловая структура для CUPS
BuildArch:      noarch

%package lpd
Summary:        LPD protocol compatibility for CUPS
Summary(ru):    Совместимость с протоколом LPD для CUPS
Requires:       %{name}%{?_isa} = %{epoch}:%{version}-%{release}
Requires:       %{name}-libs%{?_isa} = %{epoch}:%{version}-%{release}
Provides:       lpd

%package ipptool
Summary:        Tools for testing IPP printers and scanners
Summary(ru):    Инструменты для тестирования IPP-принтеров и сканеров
Requires:       %{name}-libs%{?_isa} = %{epoch}:%{version}-%{release}
Requires:       avahi

%package printerapp
Summary:        CUPS printer application utility (ippeveprinter)
Summary(ru):    Утилита printer application для CUPS (ippeveprinter)
Requires:       %{name}-libs%{?_isa} = %{epoch}:%{version}-%{release}
Requires:       avahi

%description
CUPS (Common UNIX Printing System) provides a portable printing layer for UNIX-like
operating systems. It includes the scheduler (cupsd), command-line tools, web
administration interface, filters, and backends, with IPP as the primary protocol.

%description -l ru
CUPS (Common UNIX Printing System) предоставляет универсальную систему печати для
UNIX-подобных ОС. Включает планировщик (cupsd), консольные утилиты, веб-интерфейс
администрирования, фильтры и backend'ы, используя IPP в качестве основного протокола.

%description -n %{name}-client
This subpackage contains CUPS client commands (lp/lpr and related utilities) used to
submit jobs, query queues, and manage print tasks from the command line.

%description -l ru -n %{name}-client
Этот подпакет содержит клиентские команды CUPS (lp/lpr и связанные утилиты) для
отправки заданий, просмотра очередей и управления печатью из командной строки.

%description -n %{name}-devel
Development headers, libraries, pkg-config files, and tools (cups-config) needed to
build applications that use the CUPS API.

%description -l ru -n %{name}-devel
Заголовочные файлы, библиотеки, файлы pkg-config и инструменты (cups-config),
необходимые для сборки приложений, использующих CUPS API.

%description -n %{name}-libs
Runtime shared libraries for CUPS, required by applications and utilities linked
against libcups and related components.

%description -l ru -n %{name}-libs
Runtime-библиотеки CUPS, необходимые приложениям и утилитам, использующим libcups
и связанные компоненты.

%description -n %{name}-filesystem
Filesystem layout and common directories for CUPS (configuration directories,
server helper directories, and sysusers configuration).

%description -l ru -n %{name}-filesystem
Файловая структура и общие каталоги CUPS (каталоги конфигурации, серверные каталоги
и конфигурация sysusers).

%description -n %{name}-lpd
LPD compatibility daemon and socket activation for environments that still use the
legacy LPD protocol.

%description -l ru -n %{name}-lpd
Демон совместимости LPD и socket-активация для окружений, где всё ещё используется
устаревший протокол LPD.

%description -n %{name}-ipptool
ipptool is a diagnostic tool for testing IPP implementations, printers, and scanners.
It is useful for validating IPP responses and troubleshooting IPP devices.

%description -l ru -n %{name}-ipptool
ipptool — диагностический инструмент для тестирования реализации IPP, принтеров и
сканеров. Полезен для проверки ответов IPP и диагностики IPP-устройств.

%description -n %{name}-printerapp
Utilities for running an IPP Everywhere printer application (ippeveprinter) and
related helper commands.

%description -l ru -n %{name}-printerapp
Утилиты для запуска printer application по IPP Everywhere (ippeveprinter) и связанные
вспомогательные команды.

%prep
%setup -q -n cups-%{VERSION}
%patch -P 1 -p1 -b .multilib
%patch -P 2 -p1 -b .banners
%patch -P 3 -p1 -b .no-export-ssllibs
%patch -P 4 -p1 -b .direct-usb
%patch -P 5 -p1 -b .driverd-timeout
%patch -P 6 -p1 -b .usb-paperout
%patch -P 7 -p1 -b .uri-compat
%patch -P 8 -p1 -b .freebind
%patch -P 9 -p1 -b .ipp-multifile
%patch -P 10 -p1 -b .web-devices-timeout
%patch -P 11 -p1 -b .failover
%patch -P 12 -p1 -b .dymo-deviceid
%patch -P 13 -p1 -b .monotonic

%if %{lspp}
%patch -P 100 -p1 -b .lspp
%endif

%patch -P 1000 -p1 -b .root-getnameddest
%patch -P 1001 -p1 -b .coverity-fix
%patch -P 1002 -p1 -b .make-model-trim
%patch -P 1003 -p1 -b .ipp-eve-fail
%patch -P 1004 -p1 -b .tls-system-policy
%patch -P 1005 -p1 -b .nosystem-ssloption

sed -i -e 's,^ErrorLog .*$,ErrorLog syslog,' conf/cups-files.conf.in
sed -i -e 's,^AccessLog .*$,AccessLog syslog,' conf/cups-files.conf.in
sed -i -e 's,^PageLog .*,PageLog syslog,' conf/cups-files.conf.in

perl -pi -e "s,^.SILENT:,," Makedefs.in

aclocal -I config-scripts
autoconf -f -I config-scripts

%build
export CC=%{__cc}
export CXX=%{__cxx}
export DSOFLAGS="$DSOFLAGS $RPM_LD_FLAGS"
export CFLAGS="$CFLAGS $RPM_OPT_FLAGS -DLDAP_DEPRECATED=1"
export CXXFLAGS="$CXXFLAGS $RPM_OPT_FLAGS -DLDAP_DEPRECATED=1"

%configure \
    --with-docdir=%{_datadir}/%{name}/www \
    --enable-debug \
    --enable-gssapi \
%if %{lspp}
    --enable-lspp \
%endif
    --enable-page-logging \
    --enable-relro \
    --enable-sync-on-close \
    --enable-webif \
    --with-access-log-level=actions \
    --with-cupsd-file-perm=0755 \
    --with-dbusdir=%{_sysconfdir}/dbus-1 \
    --with-log-file-perm=0600 \
    --with-ondemand=systemd \
    --with-pkgconfpath=%{_libdir}/pkgconfig \
    --with-rundir=%{_rundir}/cups \
    --with-tls=gnutls \
    --with-xinetd=no \
    --localedir=%{_datadir}/locale

%make_build

%install
make install DESTDIR=%{buildroot}

rm -rf \
    %{buildroot}%{_initddir} \
    %{buildroot}%{_sysconfdir}/init.d \
    %{buildroot}%{_sysconfdir}/rc?.d

mkdir -p %{buildroot}%{_unitdir}

find %{buildroot}%{_datadir}/cups/model -name "*.ppd" | xargs gzip -n9f

pushd %{buildroot}%{_datadir}/%{name}/ipptool
for file in color.jpg document-a4.pdf document-a4.ps document-letter.pdf document-letter.ps gray.jpg onepage-a4.pdf onepage-a4.ps onepage-letter.pdf onepage-letter.ps testfile.jpg testfile.pcl testfile.pdf testfile.ps testfile.txt
do
    mv $file{,.gz}
done
popd

%if %{use_alternatives}
pushd %{buildroot}%{_bindir}
for i in cancel lp lpq lpr lprm lpstat; do
    mv $i $i.cups
done
cd %{buildroot}%{_sbindir}
mv lpc lpc.cups
cd %{buildroot}%{_mandir}/man1
for i in cancel lp lpq lpr lprm lpstat; do
    mv $i.1 $i-cups.1
done
cd %{buildroot}%{_mandir}/man8
mv lpc.8 lpc-cups.8
popd
%endif

mkdir -p \
    %{buildroot}%{_datadir}/pixmaps \
    %{buildroot}%{_sysconfdir}/X11/sysconfig \
    %{buildroot}%{_sysconfdir}/X11/applnk/System
install -p -m 0644 %{SOURCE1} %{buildroot}%{_datadir}/pixmaps

mkdir -p %{buildroot}%{_rpmconfigdir}/macros.d
install -m 0644 %{SOURCE2} %{buildroot}%{_rpmconfigdir}/macros.d

touch %{buildroot}%{_sysconfdir}/cups/printers.conf
touch %{buildroot}%{_sysconfdir}/cups/classes.conf
touch %{buildroot}%{_sysconfdir}/cups/client.conf
touch %{buildroot}%{_sysconfdir}/cups/subscriptions.conf
touch %{buildroot}%{_sysconfdir}/cups/lpoptions

cat > %{buildroot}%{_sysconfdir}/cups/client.conf <<EOF
# MD5 Digest authentication is turned off by default
# because MD5 is marked as insecure for authentication.
#
# If you need MD5 Digest authentication and you are aware of
# potential security risk, turn MD5 Digest authentication on
# by changing the directive value to 'None'.

DigestOptions DenyMD5
EOF

mkdir -p %{buildroot}%{_datadir}/ppd

rm -rf %{buildroot}%{_mandir}/cat? %{buildroot}%{_mandir}/*/cat?
rm -f %{buildroot}%{_datadir}/applications/cups.desktop
rm -rf %{buildroot}%{_datadir}/icons
rm -rf %{buildroot}%{_datadir}/cups/banners
rm -f %{buildroot}%{_datadir}/cups/data/testprint

mkdir -p %{buildroot}%{_tmpfilesdir}
cat > %{buildroot}%{_tmpfilesdir}/cups.conf <<EOF
# See tmpfiles.d(5) for details

d %{_rundir}/cups 0755 root lp -
d %{_rundir}/cups/certs 0511 lp sys -

d /var/spool/cups/tmp - - - 30d
EOF

cat > %{buildroot}%{_tmpfilesdir}/cups-lp.conf <<EOF
# Legacy parallel port character device nodes, to trigger the
# auto-loading of the kernel module on access.
#
# See tmpfiles.d(5) for details

c /dev/lp0 0660 root lp - 6:0
c /dev/lp1 0660 root lp - 6:1
c /dev/lp2 0660 root lp - 6:2
c /dev/lp3 0660 root lp - 6:3
EOF

find %{buildroot} -type f -o -type l | sed '
s:.*\('%{_datadir}'/\)\([^/_]\+\)\(.*\.po$\):%lang(\2) \1\2\3:
/^%lang(C)/d
/^\([^%].*\)/d
' > %{name}.lang

install -m 0755 %{SOURCE3} %{buildroot}%{_sbindir}/upgrade_get_document
install -p -D -m 0644 %{SOURCE4} %{buildroot}%{_sysusersdir}/%{name}.sysusers.conf

sed -i 's,@PYTHON_SHEBANG@,#!%{__python},' %{buildroot}%{_sbindir}/upgrade_get_document

%post
sed -ne '/^\s*<Location \/admin>/ { :loop; /<\/Location>/ ! {N; b loop}; p }' %{_sysconfdir}/cups/cupsd.conf \
| grep -E '^\s*(AuthType|Require)' &> /dev/null || \
sed -i.rpmsave '/^\s*<Location \/admin>/a\  AuthType Default\n  Require user @SYSTEM' %{_sysconfdir}/cups/cupsd.conf

%{_sbindir}/upgrade_get_document

%systemd_post %{name}.path %{name}.socket %{name}.service

%post client
%if %{use_alternatives}
%{_sbindir}/alternatives --install %{_bindir}/lpr print %{_bindir}/lpr.cups 40 \
    --follower %{_bindir}/lp print-lp %{_bindir}/lp.cups \
    --follower %{_bindir}/lpq print-lpq %{_bindir}/lpq.cups \
    --follower %{_bindir}/lprm print-lprm %{_bindir}/lprm.cups \
    --follower %{_bindir}/lpstat print-lpstat %{_bindir}/lpstat.cups \
    --follower %{_bindir}/cancel print-cancel %{_bindir}/cancel.cups \
    --follower %{_sbindir}/lpc print-lpc %{_sbindir}/lpc.cups \
    --follower %{_mandir}/man1/cancel.1.gz print-cancelman %{_mandir}/man1/cancel-cups.1.gz \
    --follower %{_mandir}/man1/lp.1.gz print-lpman %{_mandir}/man1/lp-cups.1.gz \
    --follower %{_mandir}/man8/lpc.8.gz print-lpcman %{_mandir}/man8/lpc-cups.8.gz \
    --follower %{_mandir}/man1/lpq.1.gz print-lpqman %{_mandir}/man1/lpq-cups.1.gz \
    --follower %{_mandir}/man1/lpr.1.gz print-lprman %{_mandir}/man1/lpr-cups.1.gz \
    --follower %{_mandir}/man1/lprm.1.gz print-lprmman %{_mandir}/man1/lprm-cups.1.gz \
    --follower %{_mandir}/man1/lpstat.1.gz print-lpstatman %{_mandir}/man1/lpstat-cups.1.gz || :
%endif

%post lpd
%systemd_post cups-lpd.socket

%ldconfig_scriptlets libs

%preun
%systemd_preun %{name}.path %{name}.socket %{name}.service

%preun client
%if %{use_alternatives}
if [ $1 -eq 0 ] ; then
    /usr/sbin/alternatives --remove print %{_bindir}/lpr.cups || :
fi
%endif

%preun lpd
%systemd_preun cups-lpd.socket

%postun
%systemd_postun_with_restart %{name}.path %{name}.socket %{name}.service

%postun lpd
%systemd_postun_with_restart cups-lpd.socket

%triggerin -- samba-client
ln -sf %{_libexecdir}/samba/cups_backend_smb %{cups_serverbin}/backend/smb || :

%triggerun -- samba-client
[ $2 = 0 ] || exit 0
rm -f %{cups_serverbin}/backend/smb

%files -f %{name}.lang
%doc README.md CREDITS.md CHANGES.md
%{_bindir}/cupstestppd
%{_bindir}/ppdc
%if %{with bootstrap}
%{_bindir}/ippfind
%endif
%{_bindir}/ppdhtml
%{_bindir}/ppdi
%{_bindir}/ppdmerge
%{_bindir}/ppdpo
%{_sbindir}/cupsaccept
%{_sbindir}/cupsctl
%{_sbindir}/cupsd
%{_sbindir}/cupsdisable
%{_sbindir}/cupsenable
%{_sbindir}/cupsfilter
%{_sbindir}/cupsreject
%{_sbindir}/lpadmin
%{_sbindir}/lpinfo
%{_sbindir}/lpmove
%{_sbindir}/upgrade_get_document
%dir %{cups_serverbin}/daemon
%{cups_serverbin}/daemon/cups-deviced
%{cups_serverbin}/daemon/cups-driverd
%{cups_serverbin}/daemon/cups-exec
%{cups_serverbin}/backend/failover
%{cups_serverbin}/backend/http
%{cups_serverbin}/backend/https
%{cups_serverbin}/backend/ipp
%{cups_serverbin}/backend/ipps
%{cups_serverbin}/backend/lpd
%ghost %{cups_serverbin}/backend/smb
%{cups_serverbin}/backend/snmp
%{cups_serverbin}/backend/socket
%{cups_serverbin}/backend/usb
%dir %{cups_serverbin}/cgi-bin
%{cups_serverbin}/cgi-bin/admin.cgi
%{cups_serverbin}/cgi-bin/classes.cgi
%{cups_serverbin}/cgi-bin/help.cgi
%{cups_serverbin}/cgi-bin/jobs.cgi
%{cups_serverbin}/cgi-bin/printers.cgi
%{cups_serverbin}/filter/commandtops
%{cups_serverbin}/filter/gziptoany
%{cups_serverbin}/filter/pstops
%{cups_serverbin}/filter/rastertoepson
%{cups_serverbin}/filter/rastertohp
%{cups_serverbin}/filter/rastertolabel
%{cups_serverbin}/filter/rastertopwg
%dir %{cups_serverbin}/monitor
%{cups_serverbin}/monitor/bcp
%{cups_serverbin}/monitor/tbcp
%dir %{cups_serverbin}/notifier
%{cups_serverbin}/notifier/dbus
%{cups_serverbin}/notifier/mailto
%{cups_serverbin}/notifier/rss
%{_datadir}/cups/drv/sample.drv
%dir %{_datadir}/cups/examples
%{_datadir}/cups/examples/*.drv
%{_datadir}/cups/mime/mime.types
%{_datadir}/cups/mime/mime.convs
%{_datadir}/cups/ppdc/*.defs
%{_datadir}/cups/ppdc/*.h
%dir %{_datadir}/cups/templates
%{_datadir}/cups/templates/*.tmpl
%dir %{_datadir}/cups/templates/da
%{_datadir}/cups/templates/da/*.tmpl
%dir %{_datadir}/cups/templates/de
%{_datadir}/cups/templates/de/*.tmpl
%dir %{_datadir}/cups/templates/es
%{_datadir}/cups/templates/es/*.tmpl
%dir %{_datadir}/cups/templates/fr
%{_datadir}/cups/templates/fr/*.tmpl
%dir %{_datadir}/cups/templates/ja
%{_datadir}/cups/templates/ja/*.tmpl
%dir %{_datadir}/cups/templates/pt_BR
%{_datadir}/cups/templates/pt_BR/*.tmpl
%dir %{_datadir}/cups/templates/ru
%{_datadir}/cups/templates/ru/*.tmpl
%dir %{_datadir}/%{name}/usb
%{_datadir}/%{name}/usb/org.cups.usb-quirks
%dir %{_datadir}/%{name}/www
%{_datadir}/%{name}/www/images
%{_datadir}/%{name}/www/*.css
%{_datadir}/%{name}/www/index.html
%{_datadir}/%{name}/www/help
%{_datadir}/%{name}/www/robots.txt
%{_datadir}/%{name}/www/da/index.html
%{_datadir}/%{name}/www/de/index.html
%{_datadir}/%{name}/www/es/index.html
%{_datadir}/%{name}/www/fr/index.html
%{_datadir}/%{name}/www/ja/index.html
%{_datadir}/%{name}/www/ru/index.html
%{_datadir}/%{name}/www/pt_BR/index.html
%{_datadir}/%{name}/www/apple-touch-icon.png
%dir %{_datadir}/%{name}/www/da
%dir %{_datadir}/%{name}/www/de
%dir %{_datadir}/%{name}/www/es
%dir %{_datadir}/%{name}/www/fr
%dir %{_datadir}/%{name}/www/ja
%dir %{_datadir}/%{name}/www/pt_BR
%dir %{_datadir}/%{name}/www/ru
%{_datadir}/pixmaps/cupsprinter.png
%ghost %dir %attr(0770,root,lp) %{_localstatedir}/cache/cups
%ghost %dir %attr(0775,root,lp) %{_localstatedir}/cache/cups/rss
%dir %attr(1770,root,lp) %{_localstatedir}/spool/cups/tmp
%dir %attr(0710,root,lp) %{_localstatedir}/spool/cups
%dir %attr(0755,root,lp) %{_localstatedir}/log/cups
%{_mandir}/man1/cups.1.gz
%{_mandir}/man1/cupstestppd.1.gz
%{_mandir}/man1/ppdc.1.gz
%{_mandir}/man1/ppdhtml.1.gz
%{_mandir}/man1/ppdi.1.gz
%{_mandir}/man1/ppdmerge.1.gz
%{_mandir}/man1/ppdpo.1.gz
%{_mandir}/man5/classes.conf.5.gz
%{_mandir}/man5/client.conf.5.gz
%{_mandir}/man5/cups-files.conf.5.gz
%{_mandir}/man5/cups-snmp.conf.5.gz
%{_mandir}/man5/cupsd-logs.5.gz
%{_mandir}/man5/cupsd.conf.5.gz
%{_mandir}/man5/mailto.conf.5.gz
%{_mandir}/man5/mime.convs.5.gz
%{_mandir}/man5/mime.types.5.gz
%{_mandir}/man5/ppdcfile.5.gz
%{_mandir}/man5/printers.conf.5.gz
%{_mandir}/man5/subscriptions.conf.5.gz
%{_mandir}/man7/backend.7.gz
%{_mandir}/man7/filter.7.gz
%{_mandir}/man7/notifier.7.gz
%{_mandir}/man8/cups-deviced.8.gz
%{_mandir}/man8/cups-driverd.8.gz
%{_mandir}/man8/cups-exec.8.gz
%{_mandir}/man8/cups-snmp.8.gz
%{_mandir}/man8/cupsaccept.8.gz
%{_mandir}/man8/cupsctl.8.gz
%{_mandir}/man8/cupsd-helper.8.gz
%{_mandir}/man8/cupsd.8.gz
%{_mandir}/man8/cupsdisable.8.gz
%{_mandir}/man8/cupsenable.8.gz
%{_mandir}/man8/cupsfilter.8.gz
%{_mandir}/man8/cupsreject.8.gz
%{_mandir}/man8/lpadmin.8.gz
%{_mandir}/man8/lpinfo.8.gz
%{_mandir}/man8/lpmove.8.gz
%dir %attr(0755,root,lp) %{_rundir}/cups
%dir %attr(0511,lp,sys) %{_rundir}/cups/certs
%attr(0640,root,lp) %{_sysconfdir}/cups/cupsd.conf.default
%verify(not md5 size mtime) %config(noreplace) %attr(0640,root,lp) %{_sysconfdir}/cups/cupsd.conf
%verify(not md5 size mtime) %config(noreplace) %attr(0640,root,lp) %{_sysconfdir}/cups/cups-files.conf
%attr(0640,root,lp) %{_sysconfdir}/cups/cups-files.conf.default
%verify(not md5 size mtime) %config(noreplace) %attr(0644,root,lp) %{_sysconfdir}/cups/client.conf
%verify(not md5 size mtime) %config(noreplace) %attr(0600,root,lp) %{_sysconfdir}/cups/classes.conf
%verify(not md5 size mtime) %config(noreplace) %attr(0600,root,lp) %{_sysconfdir}/cups/printers.conf
%verify(not md5 size mtime) %config(noreplace) %attr(0644,root,lp) %{_sysconfdir}/cups/snmp.conf
%attr(0640,root,lp) %{_sysconfdir}/cups/snmp.conf.default
%verify(not md5 size mtime) %config(noreplace) %attr(0640,root,lp) %{_sysconfdir}/cups/subscriptions.conf
%verify(not md5 size mtime) %config(noreplace) %attr(0644,root,lp) %{_sysconfdir}/cups/lpoptions
%dir %attr(0755,root,lp) %{_sysconfdir}/cups/ppd
%config(noreplace) %{_sysconfdir}/dbus-1/system.d/cups.conf
%config(noreplace) %{_sysconfdir}/pam.d/cups
%{_tmpfilesdir}/cups.conf
%{_tmpfilesdir}/cups-lp.conf
%attr(0644,root,root) %{_unitdir}/%{name}.service
%attr(0644,root,root) %{_unitdir}/system-%{name}.slice
%attr(0644,root,root) %{_unitdir}/%{name}.socket
%attr(0644,root,root) %{_unitdir}/%{name}.path
%if %{with bootstrap}
%{_libdir}/cups/backend/dnssd
%{_mandir}/man1/ippfind.1.gz
%endif

%files client
%{_bindir}/cancel.cups
%{_bindir}/lp.cups
%{_bindir}/lpoptions
%{_bindir}/lpq.cups
%{_bindir}/lpr.cups
%{_bindir}/lprm.cups
%{_bindir}/lpstat.cups
%{_sbindir}/lpc.cups
%ghost %{_bindir}/cancel
%ghost %{_bindir}/lp
%ghost %{_bindir}/lpq
%ghost %{_bindir}/lpr
%ghost %{_bindir}/lprm
%ghost %{_bindir}/lpstat
%ghost %{_mandir}/man1/cancel.1.gz
%ghost %{_mandir}/man1/lp.1.gz
%ghost %{_mandir}/man1/lpq.1.gz
%ghost %{_mandir}/man1/lpr.1.gz
%ghost %{_mandir}/man1/lprm.1.gz
%ghost %{_mandir}/man1/lpstat.1.gz
%ghost %{_mandir}/man8/lpc.8.gz
%ghost %{_sbindir}/lpc
%{_mandir}/man1/cancel-cups.1.gz
%{_mandir}/man1/lp-cups.1.gz
%{_mandir}/man1/lpoptions.1.gz
%{_mandir}/man1/lpq-cups.1.gz
%{_mandir}/man1/lpr-cups.1.gz
%{_mandir}/man1/lprm-cups.1.gz
%{_mandir}/man1/lpstat-cups.1.gz
%{_mandir}/man8/lpc-cups.8.gz

%files libs
%license LICENSE
%license NOTICE
%{_libdir}/libcups.so.2
%{_libdir}/libcupsimage.so.2

%files filesystem
%dir %{cups_serverbin}
%dir %{cups_serverbin}/backend
%dir %{cups_serverbin}/driver
%dir %{cups_serverbin}/filter
%dir %{_datadir}/cups
%dir %{_datadir}/cups/data
%dir %{_datadir}/cups/drv
%dir %{_datadir}/cups/mime
%dir %{_datadir}/cups/model
%dir %{_datadir}/cups/ppdc
%dir %{_datadir}/ppd
%dir %attr(0755,root,lp) %{_sysconfdir}/cups
%dir %attr(0700,root,lp) %{_sysconfdir}/cups/ssl
%{_sysusersdir}/%{name}.sysusers.conf

%files devel
%{_bindir}/cups-config
%{_includedir}/cups
%{_libdir}/*.so
%{_libdir}/pkgconfig/cups.pc
%{_mandir}/man1/cups-config.1.gz
%{_rpmconfigdir}/macros.d/macros.cups

%files lpd
%{cups_serverbin}/daemon/cups-lpd
%{_mandir}/man8/cups-lpd.8.gz
%attr(0644,root,root) %{_unitdir}/cups-lpd.socket
%attr(0644,root,root) %{_unitdir}/cups-lpd@.service

%files ipptool
%{_bindir}/ipptool
%dir %{_datadir}/cups/ipptool
%{_datadir}/cups/ipptool/*
%{_mandir}/man1/ipptool.1.gz
%{_mandir}/man5/ipptoolfile.5.gz

%files printerapp
%{_bindir}/ippeveprinter
%dir %{cups_serverbin}/command
%{cups_serverbin}/command/ippevepcl
%{cups_serverbin}/command/ippeveps
%{_mandir}/man1/ippeveprinter.1.gz
%{_mandir}/man7/ippevepcl.7.gz
%{_mandir}/man7/ippeveps.7.gz

%changelog
* Fri May 01 2026 NiceOS Team <support@niceos.ru> - 2.4.19-1
- EN: - Update cups to 2.4.19.
- Upstream notes a fix for a regression in shared printing from non-local accounts (Issue #1557).
- Refresh the source reference and rebuild against the existing downstream patch set.
- RU: - Обновить cups до версии 2.4.19.
- По данным upstream, релиз исправляет регрессию в общем доступе к печати для аккаунтов не с локальной машины (Issue #1557).
- Обновить ссылку на исходники и пересобрать пакет с текущим downstream-набором патчей.


* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 2.4.11-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
