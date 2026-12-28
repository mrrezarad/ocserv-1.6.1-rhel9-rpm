%global debug_package %{nil}
Name:           ocserv
Version:        1.6.1
Release:        1%{?dist}
Summary:        OpenConnect VPN server
License:        GPL-2.0-or-later
URL:            https://ocserv.openconnect-vpn.net/
Source0:        https://www.infradead.org/ocserv/download/ocserv-%{version}.tar.xz
Source1:        https://www.infradead.org/ocserv/download/ocserv-%{version}.tar.xz.sig
BuildRequires:  gcc, meson, ninja-build, redhat-rpm-config, systemd-rpm-macros
BuildRequires:  gnutls-devel, nettle-devel, libev-devel, pam-devel, libseccomp-devel
BuildRequires:  liboath-devel, krb5-devel, libtasn1-devel, libnl3-devel, lz4-devel
BuildRequires:  protobuf-c-compiler, protobuf-compiler, protobuf-c-devel
BuildRequires:  libmaxminddb-devel, readline-devel, ipcalc, radcli-devel >= 1.2.5
BuildRequires:  socket_wrapper, uid_wrapper, /usr/bin/curl, python3, iproute
BuildRequires:  openconnect, gnutls-utils, procps-ng, diffutils, which, openssl
Requires:       iproute, iproute-tc, nftables, radcli
%{?systemd_requires}

%description
OpenConnect VPN server, its worker, occtl and ocpasswd, built from the
upstream release. Configure TLS and authentication before starting the unit.

%prep
echo 'a4d9952852e6db7b2607af9187d34ce5559a4bf21873826a876a1c71ba6fa2af  %{SOURCE0}' | sha256sum -c -
%setup -q
# Regenerate generated bindings from the upstream .proto files with EL9 protoc.
rm -f src/{ipc,ctl,cfg}.pb-c.{c,h}

%build
%set_build_flags
meson setup build --prefix=%{_prefix} --sysconfdir=%{_sysconfdir} \
    --localstatedir=%{_localstatedir} --buildtype=plain --wrap-mode=nodownload \
    -Dlocal-talloc=true -Droot-tests=false -Dtun-tests=false \
    -Dradius=enabled -Dseccomp=enabled -Dliboath=enabled -Dpam=enabled \
    -Dgssapi=enabled -Dlibnl=enabled -Dfirewall-script=nftables
ninja -C build %{?_smp_mflags}

%install
DESTDIR=%{buildroot} ninja -C build install
install -Dm0644 doc/systemd/standalone/ocserv.service %{buildroot}%{_unitdir}/ocserv.service
install -dm0750 %{buildroot}%{_sysconfdir}/ocserv

%check
build/src/ocserv --version 2>&1 | grep -F 'OpenConnect VPN Server %{version}'
# EL9's fortified libc routes syslog() to __syslog_chk(). Extend the
# test-only log interceptor so it sees the same calls. Neither this object
# nor the interceptor is installed. No change to the programs under test.
if test -f build/tests/libsyslog-shim.so; then
    gcc -shared -fPIC -o build/tests/libsyslog-shim.so tests/syslog-shim.c -ldl -x c - <<'C'
#include <stdarg.h>
#include <stdio.h>
#include <syslog.h>
void __syslog_chk(int pri, int flag, const char *fmt, ...)
{
    char message[1024];
    va_list ap;
    va_start(ap, fmt);
    vsnprintf(message, sizeof(message), fmt, ap);
    va_end(ap);
    syslog(pri, "%%s", message);
}
C
fi
meson test -C build --no-rebuild --num-processes 6 --print-errorlogs

%post
%systemd_post ocserv.service

%preun
%systemd_preun ocserv.service

%postun
%systemd_postun ocserv.service

%files
%license COPYING src/ccan/licenses src/inih/LICENSE.txt src/llhttp/LICENSE
%doc AUTHORS README.md NEWS doc/sample.config doc/README-radius.md
%dir %attr(0750,root,root) %{_sysconfdir}/ocserv
%{_sbindir}/ocserv
%{_sbindir}/ocserv-worker
%{_bindir}/occtl
%{_bindir}/ocpasswd
%{_libexecdir}/ocserv-fw
%{_unitdir}/ocserv.service
%{_mandir}/man8/ocserv.8*
%{_mandir}/man8/occtl.8*
%{_mandir}/man8/ocpasswd.8*
