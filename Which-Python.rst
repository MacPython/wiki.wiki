#####################
Which Python for OSX?
#####################

OSX comes with a version of Python installed at `/usr/bin/python`.  We'll call
this "system Python".

There are a variety of guides for working with Python on OSX (see list below),
and all of them suggest installing another Python.

Here is are some guides to installing Python on OSX:

* `Python.org <https://www.python.org/download/mac>`_
* `Python guide OSX install`_
* `MacPython wiki Python distributions`_
* `Hacker codex advice for Python setup`_

The standard options for another Python in these guides are:

* Python installed from a Python.org binary installer. Call this MacPython_
* Python installed via Homebrew_
* Python installed via MacPorts_

*********************************
Why not use system Python on OSX?
*********************************

There are various problems with system Python:

* It can be old, especially on older versions of OSX.  For example, OSX 10.6
  (Snow Leopard) has Python 2.6 as system Python, where the current standard
  Python 2 version is 2.7.  The alternative Pythons listed above are up to
  date with features and security fixes.
* Updating OSX has the potential to change or break any updates you have made
  to the Python installation, including installation of Python packages.
* System Python has an unusual setup for some Python packages that make it
  much more difficult to upgrade these packages

***************************************
System Python and extra Python packages
***************************************

Apple has kindly installed some optional Python packages into its Python, but
did that in a way that is not standard and therefore confusing to work with.

As y'all know, Python searches for packages using the `module search path`_.

.. _module search path: https://docs.python.org/2/library/sys.html#sys.path

Here is the module search path for system Python::

    $ /usr/bin/python
    Python 2.7.5 (default, Mar  9 2014, 22:15:05) 
    [GCC 4.2.1 Compatible Apple LLVM 5.0 (clang-500.0.68)] on darwin
    Type "help", "copyright", "credits" or "license" for more information.
    >>> import sys
    >>> print '\n'.join(sys.path)

    /System/Library/Frameworks/Python.framework/Versions/2.7/lib/python27.zip
    /System/Library/Frameworks/Python.framework/Versions/2.7/lib/python2.7
    /System/Library/Frameworks/Python.framework/Versions/2.7/lib/python2.7/plat-darwin
    /System/Library/Frameworks/Python.framework/Versions/2.7/lib/python2.7/plat-mac
    /System/Library/Frameworks/Python.framework/Versions/2.7/lib/python2.7/plat-mac/lib-scriptpackages
    /System/Library/Frameworks/Python.framework/Versions/2.7/Extras/lib/python
    /System/Library/Frameworks/Python.framework/Versions/2.7/lib/python2.7/lib-tk
    /System/Library/Frameworks/Python.framework/Versions/2.7/lib/python2.7/lib-old
    /System/Library/Frameworks/Python.framework/Versions/2.7/lib/python2.7/lib-dynload
    /Users/mb312/Library/Python/2.7/lib/python/site-packages
    /System/Library/Frameworks/Python.framework/Versions/2.7/Extras/lib/python/PyObjC
    /Library/Python/2.7/site-packages


The interesting entry is
`/System/Library/Frameworks/Python.framework/Versions/2.7/Extras/lib/python`
because this entry is specific to system Python.  Call this path
"Extras/lib". This directory contains some Python packages. On my OSX 10.9.4
system the directory contains a version of the numerical packages numpy_,
scipy_ and matplotlib_ and other useful packages for using the web, including
twisted_.

If you, the user, install new packages in system Python, the packages will get
written to `/Library/Python/2.7/site-packages`.  As you can see from the path
listing above, your newly installed package will therefore be lower in the
Python module path than the packages in Extras/lib.  That means that if you
try to install a new version of - say - numpy into system Python, the package
will be installed, but system Python will continue to use its own version.

Apple presumably chose this setup because they use Python for system tasks,
and they want to be able to depend on working versions of the packages
installed in Extras/lib.  This is another reason to prefer another Python for
your daily Python work.


.. _MacPython: https://www.python.org/download/mac
.. _homebrew: http://brew.sh
.. _MacPorts: https://www.macports.org
.. _Python 2 using Mac: https://docs.python.org/2/using/mac.html
.. _Python 3 using Mac: https://docs.python.org/3/using/mac.html
.. _Python Guide OSX install: http://docs.python-guide.org/en/latest/starting/install/osx
.. _MacPython wiki: https://wiki.python.org/moin/MacPython
.. _MacPython wiki Python distributions: https://wiki.python.org/moin/MacPython/PythonDistributionsForMac
.. _Hacker Codex advice for Python setup: http://hackercodex.com/guide/python-development-environment-on-mac-osx
.. _numpy: http://www.numpy.org
.. _scipy: http://www.scipy.org/scipylib/index.html
.. _matplotlib: http://matplotlib.org/
.. _twisted: https://twistedmatrix.com/trac
