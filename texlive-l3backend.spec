%global tl_name l3backend
%global tl_revision 78544

Name:		texlive-%{tl_name}
Version:	%{tl_revision}
Release:	1
Summary:	LaTeX3 backend drivers
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/required/l3backend
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/l3backend.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/l3backend.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/l3backend.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package forms parts of expl3, and contains the code used to
interface with backends (drivers) across the expl3 codebase. The
functions here are defined differently depending on the engine in use.
As such, these are distributed separately from l3kernel to allow this
code to be updated on an independent schedule.

