%define     _disable_lto    1
%define     debug_package   %{nil}

%define     tslanguage vim
%define     libname %mklibname tree-sitter-vim
%define     queryname tree-sitter-vim-queries

Name:       tree-sitter-vim
Version:    0.8.1
Release:    1
Source0:    https://github.com/tree-sitter-grammars/tree-sitter-vim/releases/download/v%{version}/tree-sitter-vim.tar.gz
Summary:    Tree-sitter VIM parser library
URL:        https://github.com/tree-sitter-grammars/tree-sitter-vim
License:    MIT
Group:      System/Libraries/C_C++

BuildRequires: tree-sitter_cli >= 0.26.6

Recommends: %{queryname} = %{EVRD}

%description
Query files for Tree-sitter VIM parser library.

%package -n %{libname}
Summary: Tree-sitter VIM parser library
Group: System/Libraries/C_C++
Requires: %{name} = %{EVRD}

%description -n %{libname}
Tree-sitter VIM parser library.

%prep
%autosetup -c -p1
tree-sitter generate src/grammar.json

%build
export CC="%{__cc}"
export CFLAGS="%{optflags}"
export LDFLAGS="%{build_ldflags}"

tree-sitter build --output libtree-sitter-vim.so

%install
install -Dm755 libtree-sitter-vim.so \
    %{buildroot}%{_libdir}/libtree-sitter-vim.so

install -d %{buildroot}%{_libdir}/tree_sitter

ln -s ../libtree-sitter-vim.so \
    %{buildroot}%{_libdir}/tree_sitter/vim.so

install -d %{buildroot}%{_datadir}/tree-sitter/queries/vim

install -m644 queries/vim/*.scm \
    %{buildroot}%{_datadir}/tree-sitter/queries/vim/

%files
%license LICENSE*
%doc README*
%{_datadir}/tree-sitter/queries/vim/

%files -n %{libname}
%{_libdir}/libtree-sitter-vim.so
%{_libdir}/tree_sitter/vim.so
