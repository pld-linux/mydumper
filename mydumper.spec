#
# Conditional build:
%bcond_without	tests		# build without tests

Summary:	MySQL Data Dumper
Name:		mydumper
Version:	1.0.19
Release:	1
License:	GPL v3
Group:		Applications/Databases
Source0:	https://github.com/mydumper/mydumper/archive/v%{version}-1/%{name}-%{version}-1.tar.gz
# Source0-md5:	3ba0c23d3b14d3c6c627084fe1ade10c
Patch0:		%{name}-cflags.patch
URL:		https://github.com/mydumper/mydumper
BuildRequires:	cmake
BuildRequires:	glib2-devel
BuildRequires:	libstdc++-devel
BuildRequires:	mysql-devel
BuildRequires:	openssl-devel
BuildRequires:	pcre2-8-devel
BuildRequires:	pkgconfig
BuildRequires:	zlib-devel
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
mydumper/myloader:
- Parallelism (hence, speed) and performance (avoids expensive
  character set conversion routines, efficient code overall)
- Easier to manage output (separate files for tables, dump metadata,
  etc, easy to view/parse data)
- Consistency - maintains snapshot across all threads, provides
  accurate master and slave log positions, etc
- Manageability - supports PCRE for specifying database and tables
  inclusions and exclusions

%prep
%setup -q -n %{name}-%{version}-1
%patch -P0 -p1

%build
install -d build
cd build
%cmake \
	..
%{__make}

%if %{with tests}
%{__make} test
%endif

%install
rm -rf $RPM_BUILD_ROOT
%{__make} install -C build \
	DESTDIR=$RPM_BUILD_ROOT

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc README.md
%config(noreplace) %verify(not md5 mtime size) %{_sysconfdir}/mydumper.cnf
%attr(755,root,root) %{_bindir}/mydumper
%attr(755,root,root) %{_bindir}/myloader
