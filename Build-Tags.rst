####################################
Fixing pypi releases with build tags
####################################

**************************************************
You can't overwrite files already uploaded to PyPI
**************************************************

If you upload files to PyPI, and then you find that the files are broken in
some way, you will soon find that PyPI will not let you do that, complaining
that there is already a file with the given filename.

********************************
Maybe because PyPI runs on a CDN
********************************

One reason that might be the case, is because PyPI runs on a `Content Delivery
Network <https://en.wikipedia.org/wiki/Content_delivery_network>`_ (CDN).

When you upload your files to pypi, it spreads copies of these files out to
the CDN.  That is one of the reasons that pypi does not allow you to upload a
file with a filename you have used before on pypi.  Because the content is
spread out across the CDN, it would take time for the new contents to replace
the old, meaning that, at least for a while, there would be two different
versions of the same file available on the CDN, depending on time and on which
part of the CDN you happened to be downloading from.

********************************************************
CDN or no, how do I to fix files uploaded for a release?
********************************************************

The upshot is - if you make a release, and upload files for that release, and
then find that you made a mistake, you cannot upload new files with the same
filenames.

Your options at that point are:

* delete the release with bad files and make a new release with a different
  version number (and therefore different file names);
* upload new versions of the release files with a *build tag* number in the
  filename.

**********
Build tags
**********

`Build tags <https://www.python.org/dev/peps/pep-0425/#use>`_ are a
little-known feature of wheel filenames that allow you to change the filenames
of PyPI wheel files, without changing the version number.

For example, here is a wheel filename with no build tag::

    h5py-2.6.0-cp27-cp27m-manylinux1_i686.whl

This filename splits at the dashes (``-``) into five tags:

* package name : ``h5py``;
* package version : ``2.6.0``;
* Python version : ``cp27`` (CPython version 2.7);
* Python ABI : ``cp27m``;
* platform : ``manylinux1_i686``.

The build tag is an optional extra tag, starting with a digit, that comes
after the package version tag and before the Python version tag. For example,
here is the same wheel filename as above, with build tag ``1``::

    h5py-2.6.0-1-cp27-cp27m-manylinux1_i686.whl

When a user asks ``pip`` to install ``h5py``, it will find the wheel with the
highest (on lexical sort) value of the build tag.  Thus pypi will find
``h5py-2.6.0-1-cp27-cp27m-manylinux1_i686.whl`` before
``h5py-2.6.0-cp27-cp27m-manylinux1_i686.whl`` and
``h5py-2.6.0-2-cp27-cp27m-manylinux1_i686.whl`` before
``h5py-2.6.0-1-cp27-cp27m-manylinux1_i686.whl``.

If you need to fix the files for a release, you can make new versions of the
files with a new (or higher) build tag, and upload those to pypi.  In due
course pip will find the files with the highest build tag.

For safety, I (MB) recommend removing the old broken files from pypi, after
you have uploaded the fixed files with a build tag.

See: `add_build.py
<https://gist.github.com/matthew-brett/1b2e76d0f4993c1ff6c1ed4d16a7384d>`_ for
a script to add build tags to wheel filenames.
