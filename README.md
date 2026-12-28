# ocserv 1.6.1 RPM for RHEL 9, AlmaLinux 9 and Rocky Linux 9

Community packaging of [OpenConnect VPN Server 1.6.1](https://ocserv.openconnect-vpn.net/download.html) for x86_64. Built from the signed upstream release with no patches to the server, worker, occtl or ocpasswd. This is an independent build for RHEL 9 and compatible distributions.

[Download the x86_64 RPM](https://github.com/mrrezarad/ocserv-1.6.1-rhel9-rpm/releases/download/v1.6.1-1.el9/ocserv-1.6.1-1.el9.x86_64.rpm) · [Release files and checksums](https://github.com/mrrezarad/ocserv-1.6.1-rhel9-rpm/releases/tag/v1.6.1-1.el9) · [راهنمای فارسی](README.fa.md)

Tested on AlmaLinux 9.8 and 9.9 (x86_64). RHEL 9 and Rocky Linux 9 are compatibility targets and were not tested directly.

## Why we built this RPM

Unfortunately, the [EPEL 9 package for RHEL 9 and compatible systems](https://packages.fedoraproject.org/pkgs/ocserv/ocserv/epel-9.html) had been on **ocserv 1.4.1** since February 2026. By December, [the ocserv project](https://ocserv.openconnect-vpn.net/download.html) had released **1.6.1**. To make the latest release available on EL9, we adapted the build and packaging for the libraries and tools shipped with EL9 and built this RPM ourselves. The upstream ocserv source code remains unchanged.

## Install

Use an EL9 x86_64 system with BaseOS, AppStream and [EPEL 9](https://docs.fedoraproject.org/en-US/epel/getting-started/) enabled. Follow the EPEL instructions for your distribution, including CodeReady Builder on RHEL or CRB on compatible distributions.

This RPM uses the standard package name `ocserv` and paths under `/usr`. If another build is already installed, review the transaction and back up your files before proceeding. Check the version and paths of any locally built binaries as well. Use a clean test machine first.

```bash
base=https://github.com/mrrezarad/ocserv-1.6.1-rhel9-rpm/releases/download/v1.6.1-1.el9
pkg=ocserv-1.6.1-1.el9.x86_64.rpm
curl -fLO "$base/$pkg" &&
curl -fLO "$base/SHA256SUMS" &&
sha256sum --check --ignore-missing SHA256SUMS &&
sudo dnf install "./$pkg"
```

```bash
rpm -q ocserv
rpm -V ocserv
/usr/sbin/ocserv --version
```

The RPMs are unsigned. The SHA-256 file checks download integrity. The upstream OpenPGP signature applies to the source archive only.

## Configure before starting

The package includes the upstream standalone systemd unit, the nftables helper, manuals and the upstream sample at `/usr/share/doc/ocserv/sample.config`. It ships no active configuration, client profile, server credentials or certificates. Installation does not start the daemon or set up routing, forwarding or NAT.

Create your own `/etc/ocserv/ocserv.conf` using [the upstream manual](https://ocserv.openconnect-vpn.net/ocserv.8.html). The sample contains test paths, example networks and virtual hosts. Review all settings, provide your own TLS certificate and private key, and select your authentication backend. Standard upstream RADIUS support uses the EL9 radcli library. For file-based authentication, use `ocpasswd` and the file path selected in your configuration.

After configuration and review of your network policy, run:

```bash
sudo /usr/sbin/ocserv -t -c /etc/ocserv/ocserv.conf &&
sudo systemctl enable --now ocserv
sudo occtl show status
```

## Source and rebuild

The [source RPM](https://github.com/mrrezarad/ocserv-1.6.1-rhel9-rpm/releases/download/v1.6.1-1.el9/ocserv-1.6.1-1.el9.src.rpm) contains the spec, the original project tarball and its detached signature. Upstream documentation and test fixtures inside that tarball are public examples. They are not deployed as live settings.

Verified upstream signing fingerprint: `1F42418905D8206AA754CCDC29EE58B996865171` ([project key information](https://ocserv.openconnect-vpn.net/download.html)).

Upstream archive SHA-256: `a4d9952852e6db7b2607af9187d34ce5559a4bf21873826a876a1c71ba6fa2af`.

To rebuild on a dedicated EL9 builder with EPEL and CRB or CodeReady Builder enabled:

```bash
sudo dnf install rpm-build dnf-plugins-core
sudo dnf builddep ./ocserv.spec
mkdir -p "$HOME/rpmbuild/SOURCES"
for ext in tar.xz tar.xz.sig; do
  curl -fL "https://www.infradead.org/ocserv/download/ocserv-1.6.1.$ext" \
    -o "$HOME/rpmbuild/SOURCES/ocserv-1.6.1.$ext" || exit 1
done
# Import and check the upstream public key first.
gpg --verify "$HOME/rpmbuild/SOURCES/ocserv-1.6.1.tar.xz.sig" \
  "$HOME/rpmbuild/SOURCES/ocserv-1.6.1.tar.xz" &&
rpmbuild -ba --define '_buildhost build.el9.invalid' ./ocserv.spec
```

The build regenerates protobuf bindings using EL9 tools and selects the talloc implementation included by upstream. During tests, a log capture helper handles glibc's fortified syslog entry point. This test helper is excluded from the installed package. The spec disables tests that require root or TUN during the unprivileged build.

## License

ocserv and this packaging are provided under GPL-2.0-or-later. See [COPYING](COPYING) and the component notices in the source archive.
