# encoding: utf-8

import pytest

from ckan import model
from ckan.tests import factories as ckan_factories

import ckanext.archiver.model as archiver_model

Archival = archiver_model.Archival


class TestArchival(object):

    @pytest.fixture(autouse=True)
    def initial_data(self):
        archiver_model.init_tables(model.meta.engine)

    def test_create(self):
        dataset = ckan_factories.Dataset()
        resource = ckan_factories.Resource(package_id=dataset['id'])
        archival = Archival.create(resource['id'])
        assert isinstance(archival, Archival)
        assert archival.package_id == dataset['id']
