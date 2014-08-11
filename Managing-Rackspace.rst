##############################
Managing the Rackspace account
##############################

The Rackspace account belongs to the scikit-learn team.  Rackspace donated
these resources to the scikit-learn team, and Olivier Grisel kindly let us use
them.

We are currently only using a sub-account that can upload to a Rackspace cloud
files container (see `Rackspace cloud files`_) on a content delivery network
(CDN) (see `Rackspace CDN`_).

The scikit-image team set up a URL to point to the container at
http://wheels.scikit-image.org.  You can also use the `raw rackspace URL`_.

Chris Barker and Matthew Brett and Olivier Grisel have the credentials to this
account at the moment.

**********************************
Using the content delivery network
**********************************

The container is on a content delivery network (CDN), so the files do not
become live until a short while after they get uploaded.  New files appear
relatively quickly (say 5 minutes).  You may have to wait up to 15 minutes for
files to update from previous versions.  This is due to the `CDN
time-to-live`_ feature.  If you are waiting for new wheels to arrive, you may
want to wait 15 minutes, or refresh the directory listing to get the file
modification times.

***********************************
Setting up new Rackspace containers
***********************************

`Rackspace containers`_ are not the same as directories on a file-system; they
cannot have sub-directories.

If you want to make a new container for wheels upload, you can do this via the
`rackspace web interface`_.

Get to the root directory for the account (you get there from the initial
login).  Create a container.  You probably want to enable CDN so the files are
visible via http / https.  You may also want to set the `CDN time-to-live`_ to
the minimum value (currently 900 seconds == 15 minutes) so the files become
visible and get updated as quickly as possible.

If you want to enable web directory listing on these containers, you need to
jump through some hoops.  It is most easily done with a pyrax_ script - see
[[set_directory_listings|set_directory_listings.py]].  This automates the
`manual procedure <https://community.rackspace.com/products/f/25/t/1736>`_

.. _rackspace containers: http://www.rackspace.com/knowledge_center/article/what-is-a-container-in-cloud-files
.. _rackspace web interface: https://mycloud.rackspace.com
.. _rackspace cloud files: http://www.rackspace.com/cloud/files
.. _rackspace CDN: http://www.rackspace.com/cloud/files/features/#cdn
.. _raw rackspace URL: https://3f23b170c54c2533c070-1c8a9b3114517dc5fe17b7c3f8c63a43.ssl.cf2.rackcdn.com
.. _CDN time-to-live: http://www.rackspace.com/knowledge_center/frequently-asked-question/what-is-the-ttl-attribute-in-a-cloud-files-container
.. _pyrax: https://github.com/rackspace/pyrax
