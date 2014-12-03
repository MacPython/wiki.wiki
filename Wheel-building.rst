############################
MacPython OSX wheel building
############################

The MacPython organization houses some repositories that projects use for
building OSX wheels.

* matplotlib-wheels_
* scikit-learn-wheels_

************************
How the build repos work
************************

The repos work via travis-ci_.  Triggering a build via the travis-ci web
interface or a commit to the repo causes the ``.travis.yml`` file to be run,
executing these steps:

* download and install of Python.org Python (see [[Spinning Wheels]])
* build of a standard OSX wheel (however the project defines 'standard')
* wheel install into a virtualenv
* tests using the project's standard testing procedure
* upload of built wheel to a Rackspace container pointed to by
  http://wheels.scikit-image.org

***************
The upload step
***************

In order for the upload to work, the ``.travis.yml`` needs to have a section
like this::

    before_deploy: cd matplotlib/dist
    deploy:
    provider: cloudfiles
    username: travis-worker
    api_key:
        secure: K9JEFezfB40JDYntdoBKfxFD6qAlWGo1WaNM269JUAS6+8taD8gLOe83r1hyZWa0m2hdTilk0ySDUxjs+aTe2f4+ES+s8aiORSTFHChMUL/7+vteaHUle3BEuUDx23mnx5XNQT/n1gX2WkWwqZMH7JDAsHbexuquQZfJVAWRpo4=
    region: ORD
    container: wheels
    skip_cleanup: true

The ``api_key`` ``secure`` entry is a Rackspace API key encrypted against the
`travis encryption keys`_ of the repository.  See the link for details, but in
short, to set these up, you probably want to install the `travis command line
client`_, ``cd`` into the wheel building repo, and run::

    travis encrypt <the rackspace API key>

where "<the rackspace API key>" is the key referred to below.  This gives you
output something like::

  secure: "fC8a017zdgsbkxZRcJrIrEa35LyzJJEyxTHkbMG/gVJKLhzMLKdw7F6FnsUyxu/RHA5FHE5D2S7X471dNU/xfCYJjWkzvHlrZrwQ5vwJ0KGIRE46KiO0URBGoGFQWI1WPhOeirIJ0ZLaahTYLbXYnQRhM2mOjCmIY74jPSTrrvg="

which you can put back into the ``.travis.yml`` file, replacing the current
``api_key`` section.

**************
Upload to pypi
**************

When the wheels are available in the Rackspace container, you can upload these
using the ``wheel-upload`` script in the `terryfy repo
<https://github.com/MacPython/terryfy>`_.

*********************
The Rackspace account
*********************

The Rackspace account belongs to the scikit-learn team.  Rackspace donated
these resources to the scikit-learn team, and Olivier Grisel kindly let us use
them.

The wheel builders use a sub-account that can upload to a Rackspace cloud
files container (see `Rackspace cloud files`_) on a content delivery network
(CDN) (see `Rackspace CDN`_).

The scikit-image team set up a URL to point to the container at
http://wheels.scikit-image.org.  You can also use the `raw rackspace URL`_.

Because the container is on a content delivery network (CDN), the files do not
become live until a short while after they get uploaded.  New files appear
relatively quickly (say 5 minutes).  You may have to wait up to 15 minutes for
files to update from previous versions.  This is due to the `CDN
time-to-live`_ feature.  If you are waiting for new wheels to arrive, you may
want to wait 15 minutes, or refresh the directory listing to get the file
modification times.

Chris Barker and Matthew Brett and Olivier Grisel have the credentials to this
account at the moment.  If you need us to set up the travis key (above),
please open an issue on a wheel building repository and let us know via email
or by using the github ``@matthew-brett`` etc notification feature.

See [[Managing Rackspace]].

.. _matplotlib-wheels: https://github.com/MacPython/matplotlib-wheels
.. _scikit-learn-wheels: https://github.com/MacPython/scikit-learn-wheels
.. _travis-ci: http://travi-ci.org
.. _travis encryption keys: http://docs.travis-ci.com/user/encryption-keys
.. _travis command line client: https://github.com/travis-ci/travis.rb
.. _rackspace cloud files: http://www.rackspace.com/cloud/files
.. _rackspace CDN: http://www.rackspace.com/cloud/files/features/#cdn
.. _raw rackspace URL: https://3f23b170c54c2533c070-1c8a9b3114517dc5fe17b7c3f8c63a43.ssl.cf2.rackcdn.com
.. _CDN time-to-live: http://www.rackspace.com/knowledge_center/frequently-asked-question/what-is-the-ttl-attribute-in-a-cloud-files-container
