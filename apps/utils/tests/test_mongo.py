from django.test import SimpleTestCase, override_settings

from apps.utils.mongo import get_database, get_mongo_client


class MongoConnectionTests(SimpleTestCase):
    def setUp(self):
        get_mongo_client.cache_clear()

    def tearDown(self):
        get_mongo_client.cache_clear()

    def test_pymongo_is_installed(self):
        import pymongo

        self.assertTrue(pymongo.version)

    @override_settings(MONGODB_URL="mongodb://127.0.0.1:1", MONGODB_DB="sailmates")
    def test_get_database_uses_settings_name(self):
        db = get_database()
        self.assertEqual(db.name, "sailmates")

    @override_settings(MONGODB_URL="mongodb://127.0.0.1:1", MONGODB_DB="sailmates")
    def test_get_mongo_client_is_cached_per_url(self):
        first = get_mongo_client()
        second = get_mongo_client()
        self.assertIs(first, second)
