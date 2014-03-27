[Wheels](http://legacy.python.org/dev/peps/pep-0425) are the new standard
binary installation format for Python.

Many projects provide wheels now : http://pythonwheels.com

However, only some of these wheels are binary wheels.

## Binary wheels on OSX

In the old days, pip would only install binary wheels on Windows.  But, on
[January 1st 2014](http://pip.readthedocs.org/en/latest/news.html), pip
started installing matching binary wheels for OSX ([the relevant pull
request](https://github.com/pypa/pip/pull/1278)).

Some projects that already have such wheels are:

* [pyzmq](https://pypi.python.org/pypi/pyzmq/14.0.1)
* [gnureadline](https://pypi.python.org/pypi/gnureadline/6.2.5)
* [numpy](https://pypi.python.org/pypi/numpy)

## Will pip give me a broken wheel?

"Matching binary wheels" are wheels with a filename that matches the
installing pip's Python version, Python ABI version, and the [platform
tag](http://legacy.python.org/dev/peps/pep-0425/#platform-tag).

At first, [some worried](https://github.com/pypa/pip/pull/1278) that this tag
system might cause trouble for people installing OSX binary wheels into
unusual Python versions, such as homebrew and macports.

In practice though, the platform tag does a good job of preventing pip from
installing a wheel that won't work.

Here's an example wheel filename:
`numpy-1.8.0-cp27-none-macosx_10_6_intel.whl`.  The name splits at dashes
into:

* numpy (package name)
* 1.8.0 (package version)
* cp27 (CPython 2.7 - Python version)
* none (Python ABI number - only applies to Pythons >= 3
* macosx_10_6_intel (platform tag)

The platform tag comes from the output of `python -c "import distutils.util;
print(distutils.util.get_platform())"` on the platform *building* the wheel.
I built the wheel `numpy-1.8.0-cp27-none-macosx_10_6_intel.whl`. with Python
2.7 from a Python.org binary installer on an OSX 10.9 machine.  The OSX
platform tag further breaks down to:

* macosx
* 10\_6 (the version of the SDK used to compile Python)
* intel (short-hand for a fat binary containing x86\_64 and i386 objects)

As you see, the SDK part of the tag is not from the OSX running on the machine
I was building from but from the distutils configuration on the Python I was
building for. In this case I was building for a Python.org binary, and that
Python.org binary gave `macosx-10.6-intel` from distutils `get_platform()`.

At the moment, for pip to accept to the wheel as matching its own platform,
these values have to match exactly.  Meaning, that the Python running pip on
the installing machine has to have a value from
``distutils.util.get_platform()`` that matches ``macosx_10_6_intel`` exactly
(after converting dots and dashes to underscores).

Here are some values of ``distutils.util.get_platform()`` for different Pythons on OSX:

| Python source | Python version | OSX version | ``get_platform()`` |
| --------------|----------------|-------------|--------------------|
| Python.org    | 2.7            | 10.9        | macosx-10.6-intel  |
| System Python | 2.7            | 10.9        | macosx-10.9-intel  |
| Macports      | 2.7            | 10.9        | macosx-10.9-x86\_64 |
| Homebrew      | 2.7            | 10.9        | macosx-10.9-x86\_64 |
| Python.org    | 3.4            | 10.9        | macosx-10.6-intel  |
| Python.org    | 2.7            | 10.7        | macosx-10.6-intel  |
| System Python | 2.7            | 10.7        | macosx-10.7-intel  |

You get the idea.  Python.org Pythons all use the 10.6 SDK, and have fat
(x86\_64 and i386) architecture in them.  System Pythons use the SDK for the
OSX they ship with, and also have fat architecture.  Homebrew and Macports
Python have the SDK for the OSX they are installing on, and x86_64
architecture only.

This tells us two things. First - wheels built with Python.org Python will
have platform tags that *only* match other Python.org Python installations.
So, at the moment, pip won't install them into system Python (wrong SDK) or
homebrew or macports Python (wrong SDK and different architecture).  Second,
the Python.org wheels will in fact have the correct architecture and
compatible SDK for all the other Pythons listed.  Why?  Because having a fat
binary includes having x86_64, so is compatible with x86_64-only builds.
Stuff compiled with the 10.6 SDK should also be compatible with stuff built
against later SDK versions (up to and including 10.9). You can demonstrate
this to yourself by renaming the wheel above to - for example -
`numpy-1.8.0-cp27-none-macosx_10_9_x86_64.whl` and then installing into a
homebrew python on OSX 10.9.  Sure enough, it installs, imports and tests
without problem.

## 

Python.org wheels are safe to distribute because:

1. pip will only install the wheel into a Python.org Python by default and
2. The architecture and SDK versions are in fact compatible with system
   Python, homebrew Python and macports Python.

## The future

In fact, because it's possible to work out which wheels are compatible between
Pythons, Min Ragan-Kelley proposed that pip should recognize that prior SDKs
match later OSX versions, and fat binaries should match sensible single
architectures [PR](https://github.com/pypa/pip/pull/1465) and
[discussion](https://mail.python.org/pipermail/distutils-sig/2014-March/023977.html).  The 

## The risk

Of course, it is possible to build a wheel that won't work on all machines.  There have been rumors of binaries built on later OSX versions with the 10.6 SDK, that don't in fact run on 10.6.  I personally haven't come across this.  Asking around, I don't know of an instance of a binary built on a 10.6 machine with 10.6 SDK, that won't run on later OSX versions, but I'm happy to hear otherwise.

It's also possible to distribute wheels that depend on other dynamic libraries that aren't available on the machine you're installing on.  For example, scipy builds by default depend on the Fortran run-time dynamic libraries, that are installed somewhere else on the system.  If you naively distribute a wheel linking to these, and try and install on a machine without the libraries, you'll get an error when you try to import the compiled code.  You can check and fix this with the [delocate utility](https://github.com/matthew-brett/delocate), but it isn't usually necessary; most simple Python extensions only depend on OSX system libraries in `/usr/lib` or `/System` that are available across OSX versions. 


https://github.com/pypa/pip/pull/1465


https://github.com/pypa/pip/pull/1465



The Python version and Python ABI number ensure that extensions in the wheel can only be installed by Pythons with matching ABIs.
https://mail.python.org/pipermail/distutils-sig/2014-March/023977.html
[3] https://github.com/pypa/pip/pull/1465
[4] http://legacy.python.org/dev/peps/pep-0425/#compressed-tag-sets

http://kerbin.bic.berkeley.edu/wheelhouse
https://nipy.bic.berkeley.edu/scipy_installers/
