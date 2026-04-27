Name:           mailcap
Version:        2.1.54
Release:        1%{?dist}
Summary:        Defines default actions for MIME types
Summary(ru):    Определяет действия по умолчанию для типов MIME
License:        LicenseRef-Fedora-Public-Domain AND MIT AND metamail
URL:            https://pagure.io/mailcap
Source0:        https://pagure.io/releases/mailcap/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  make
BuildRequires:  perl
BuildRequires:  python3

%description
The mailcap package provides configuration files that map MIME types to default
actions and applications used to open or handle content. This helps
applications choose appropriate handlers based on file MIME type.

%description -l ru
Пакет mailcap содержит конфигурационные файлы, которые сопоставляют MIME-типы с
действиями и приложениями по умолчанию для открытия и обработки содержимого. Это
позволяет программам автоматически выбирать подходящие обработчики по MIME-типу
файла.

%package -n     nginx-mimetypes
Summary:        Additional MIME types for nginx from the mailcap package
Summary(ru):    Дополнительные типы MIME для nginx из пакета mailcap
License:        LicenseRef-Fedora-Public-Domain
Requires:       nginx

%description -n nginx-mimetypes
This subpackage provides the nginx MIME types file shipped by mailcap.

%description -l ru -n nginx-mimetypes
Подпакет содержит файл MIME-типов для nginx, поставляемый пакетом mailcap.

%prep
%autosetup -n %{name}-%{version}

%build
%make_build

%install
%make_install sysconfdir=%{_sysconfdir} mandir=%{_mandir}

%check
%make_build check

%files
%license COPYING
%doc NEWS
%config(noreplace) %{_sysconfdir}/mailcap
%config(noreplace) %{_sysconfdir}/mime.types
%{_mandir}/man5/mailcap.*

%files -n nginx-mimetypes
%license COPYING
%doc NEWS
%config(noreplace) %{_sysconfdir}/nginx/mime.types

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 2.1.54-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
