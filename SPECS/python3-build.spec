%global srcname build

Name:           python3-build
Version:        1.2.2.post1
Release:        1%{?dist}
Summary:        Build and install Python distributions
Summary(ru):    Сборка и установка дистрибутивов Python
License:        MIT
URL:            https://github.com/pypa/build
Source0:        https://github.com/pypa/build/archive/refs/tags/%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-flit-core
BuildRequires:  python3-pip
BuildRequires:  python3-wheel

%if 0%{?with_check}
BuildRequires:  python3-filelock
BuildRequires:  python3-pyproject_hooks
BuildRequires:  python3-pytest
BuildRequires:  python3-tomli
%endif

Requires:       python3
Requires:       python3-flit-core
Requires:       python3-pyproject_hooks

%description
python3-build is a simple, correct Python build frontend for PEP 517.
It helps build source distributions and wheels for Python projects using standard tooling and formats.

%description -l ru
python3-build — это простой и корректный фронтенд сборки Python (PEP 517).
Он помогает собирать исходные архивы и wheel-пакеты для проектов Python, используя стандартные инструменты и форматы.

%prep
%autosetup -p1 -n %{srcname}-%{version}

%build
%pyproject_wheel

%install
%pyproject_install

find %{buildroot} -type f \( -name '*.pyc' -o -name '*.pyo' \) -delete
find %{buildroot} -type d -name '__pycache__' -empty -delete

%check
# RU: Сетевые операции на билдере запрещены; не скачиваем зависимости из PyPI во время сборки.
# EN: Network operations are forbidden on builders; do not download dependencies from PyPI during build.
deps_ok=1
%{__python3} - <<'PY' || deps_ok=0
import importlib.util

missing = [m for m in ("pytest", "pytest_mock", "flaky") if importlib.util.find_spec(m) is None]
if missing:
    print("SKIP: missing test dependencies: " + ", ".join(missing))
    raise SystemExit(1)
PY
if [ $deps_ok -eq 0 ]; then
    exit 0
fi

# RU: Пропускаем тесты, требующие интернет-соединения или дополнительных зависимостей.
# EN: Skip tests that require network access or extra dependencies.
%pytest -k "not (test_build_package or \
                 test_build_package_via_sdist or \
                 test_output[via-sdist-isolation] or \
                 test_output[wheel-direct-isolation] or \
                 test_wheel_metadata[True] or \
                 test_wheel_metadata_isolation or \
                 test_with_get_requires or \
                 test_build_sdist or \
                 test_build_wheel[from_sdist] or \
                 test_build_wheel[direct] or \
                 test_uv_impl_install_cmd_well_formed or \
                 test_venv_creation[uv-venv+uv-None] or \
                 test_requirement_installation or \
                 test_external_uv_detection_success or \
                 test_output[False-via-sdist-isolation] or \
                 test_output[False-wheel-direct-isolation] or \
                 test_verbose_output or \
                 test_build_wheel[False-from_sdist] or \
                 test_build_wheel[False-direct] or \
                 test_wheel_metadata[False-True] or \
                 test_venv_creation[pip-virtualenv+pip-True] or \
                 test_venv_creation[pip-virtualenv+pip-None] or \
                 test_init[False] or \
                 test_output[False-via-sdist-no-isolation] or \
                 test_output[False-wheel-direct-no-isolation] or \
                 test_output[False-sdist-direct-no-isolation] or \
                 test_output[False-sdist-and-wheel-direct-no-isolation])"

%files
%license LICENSE
%doc README.md
%{_bindir}/pyproject-build
%{python3_sitelib}/*

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 1.2.2.post1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
