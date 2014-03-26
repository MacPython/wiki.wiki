[Wheels](http://legacy.python.org/dev/peps/pep-0425) are a new binary installation format for Python.

Many projects provide wheels now : http://pythonwheels.com

However, only some of these wheels are binary wheels.

In the old days, pip would only install binary wheels on Windows.  But, on [January 1st 2014](http://pip.readthedocs.org/en/latest/news.html), pip started installing matching binary wheels for OSX ([the relevant pull request](https://github.com/pypa/pip/pull/1278)).

Some projects that already have such wheels are:

* [pyzmq](https://pypi.python.org/pypi/pyzmq/14.0.1)
* [gnureadline](https://pypi.python.org/pypi/gnureadline/6.2.5)
* [numpy](https://pypi.python.org/pypi/numpy)

"Matching binary wheels" are wheels with a filename that matches pip's Python version, Python ABI version, and the [platform tag](http://legacy.python.org/dev/peps/pep-0425/#platform-tag).

At first, [some worried](https://github.com/pypa/pip/pull/1278) that this tag system might cause trouble for people installing OSX binary wheels into unusual Python versions, such as homebrew and macports.

This proved not to be the case, because of the values of the platform tag on these versions.

[3] https://github.com/pypa/pip/pull/1465
[4] http://legacy.python.org/dev/peps/pep-0425/#compressed-tag-sets

http://kerbin.bic.berkeley.edu/wheelhouse
https://nipy.bic.berkeley.edu/scipy_installers/