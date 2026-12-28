# بستهٔ ocserv 1.6.1 برای RHEL 9، AlmaLinux 9 و Rocky Linux 9

[دانلود RPM برای x86_64](https://github.com/mrrezarad/ocserv-1.6.1-rhel9-rpm/releases/download/v1.6.1-1.el9/ocserv-1.6.1-1.el9.x86_64.rpm) · [فایل‌های انتشار و SHA-256](https://github.com/mrrezarad/ocserv-1.6.1-rhel9-rpm/releases/tag/v1.6.1-1.el9)

این بسته حاصل ساخت مستقل از [سورس امضاشدهٔ پروژه](https://ocserv.openconnect-vpn.net/download.html) است. برنامهٔ اصلی، worker، ابزارهای occtl و ocpasswd، بنر و اکانتینگ RADIUS همگی رفتار استاندارد پروژه را دارند.

آزمون‌ها روی AlmaLinux 9.8 و 9.9 انجام شده‌اند. نصب روی RHEL و Rocky Linux مستقیماً آزمایش نشده است.

## چرا این بسته را ساختیم؟

متأسفانه از فوریهٔ ۲۰۲۶ تا زمان انتشار این بسته در دسامبر، نسخهٔ ocserv در [مخزن EPEL 9 برای RHEL 9 و توزیع‌های سازگار](https://packages.fedoraproject.org/pkgs/ocserv/ocserv/epel-9.html) همچنان **۱.۴.۱** بود. در این فاصله، [پروژهٔ اصلی ocserv](https://ocserv.openconnect-vpn.net/download.html) نسخهٔ **۱.۶.۱** را منتشر کرد. برای اینکه کاربران RHEL 9 بتوانند آخرین نسخه را نصب کنند، خودمان فرایند ساخت و بسته‌بندی را با کتابخانه‌ها و ابزارهای EL9 سازگار کردیم و این RPM را ساختیم. کد اصلی ocserv بدون تغییر مانده است.

## نصب

روی سیستم x86_64 از خانوادهٔ EL9، پیش‌نیازهای [EPEL 9](https://docs.fedoraproject.org/en-US/epel/getting-started/) را متناسب با توزیع فعال کنید. این پیش‌نیازها شامل CodeReady Builder روی RHEL یا CRB روی توزیع‌های سازگار است.

نام بسته `ocserv` است و فایل‌های اجرایی در مسیرهای استاندارد سیستم نصب می‌شوند. اگر نسخهٔ دیگری دارید، قبل از نصب از تنظیمات نسخهٔ پشتیبان بگیرید و فهرست تغییرات DNF را بخوانید.

```bash
base=https://github.com/mrrezarad/ocserv-1.6.1-rhel9-rpm/releases/download/v1.6.1-1.el9
pkg=ocserv-1.6.1-1.el9.x86_64.rpm
curl -fLO "$base/$pkg" &&
curl -fLO "$base/SHA256SUMS" &&
sha256sum --check --ignore-missing SHA256SUMS &&
sudo dnf install "./$pkg"
```

خود RPM امضای دیجیتال ندارد. فایل SHA-256 برای بررسی صحت دانلود است. امضای سازندهٔ اصلی مخصوص آرشیو سورس است.

## راه‌اندازی

بسته هیچ پیکربندی فعال، پروفایل کاربر، گواهی سرور یا کلید خصوصی نصب نمی‌کند. نمونهٔ عمومی پروژه در `/usr/share/doc/ocserv/sample.config` قرار دارد و شامل مسیرها و شبکه‌های آزمایشی است. فایل `/etc/ocserv/ocserv.conf` را طبق [راهنمای اصلی](https://ocserv.openconnect-vpn.net/ocserv.8.html) با تنظیمات احراز هویت، گواهی TLS و شبکهٔ خودتان بسازید. مسیریابی و فایروال به‌صورت خودکار تغییر نمی‌کنند.

```bash
/usr/sbin/ocserv --version
sudo /usr/sbin/ocserv -t -c /etc/ocserv/ocserv.conf &&
sudo systemctl enable --now ocserv
sudo occtl show status
```

دستور ساخت مجدد، مشخصات امضای سورس و مجوزها در [راهنمای انگلیسی](README.md) آمده‌اند.
