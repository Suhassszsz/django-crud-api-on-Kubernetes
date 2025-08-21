import unittest
from rest_framework.test import APIRequestFactory
from unittest.mock import patch, MagicMock

from core.views import ItemListCreate, ItemDetail


class ItemViewsUnitTest(unittest.TestCase):
    def setUp(self):
        self.factory = APIRequestFactory()

    @patch("core.views.ItemListCreate.perform_create")
    @patch("core.views.ItemListCreate.get_serializer")
    def test_create_item(self, mock_get_serializer, mock_perform_create):
        serializer_instance = MagicMock()
        serializer_instance.data = {"id": 1, "name": "Mocked"}
        mock_get_serializer.return_value = serializer_instance

        request = self.factory.post("/items/", {"name": "Mocked"}, format="json")
        response = ItemListCreate.as_view()(request)

        self.assertEqual(response.status_code, 201)
        mock_get_serializer.assert_called_once()
        mock_perform_create.assert_called_once_with(serializer_instance)

    @patch("core.views.ItemListCreate.get_queryset")
    @patch("core.views.ItemListCreate.get_serializer")
    def test_get_items(self, mock_get_serializer, mock_get_queryset):
        mock_get_queryset.return_value = ["item1"]
        mock_get_serializer.return_value.data = [{"id": 1, "name": "Mocked"}]

        request = self.factory.get("/items/")
        response = ItemListCreate.as_view()(request)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data, [{"id": 1, "name": "Mocked"}])
        mock_get_queryset.assert_called_once()

    @patch("core.views.ItemDetail.perform_update")
    @patch("core.views.ItemDetail.get_object")
    @patch("core.views.ItemDetail.get_serializer")
    def test_update_item(self, mock_get_serializer, mock_get_object, mock_perform_update):
        obj = MagicMock()
        mock_get_object.return_value = obj
        serializer_instance = MagicMock()
        serializer_instance.data = {"id": 1, "name": "Updated"}
        mock_get_serializer.return_value = serializer_instance

        request = self.factory.put("/items/1/", {"name": "Updated"}, format="json")
        response = ItemDetail.as_view()(request, pk=1)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data, {"id": 1, "name": "Updated"})
        mock_perform_update.assert_called_once_with(serializer_instance)

    @patch("core.views.ItemDetail.perform_destroy")
    @patch("core.views.ItemDetail.get_object")
    def test_delete_item(self, mock_get_object, mock_perform_destroy):
        obj = MagicMock()
        mock_get_object.return_value = obj

        request = self.factory.delete("/items/1/")
        response = ItemDetail.as_view()(request, pk=1)

        self.assertEqual(response.status_code, 204)
        mock_get_object.assert_called_once()
        mock_perform_destroy.assert_called_once_with(obj)


if __name__ == "__main__":
    unittest.main()
