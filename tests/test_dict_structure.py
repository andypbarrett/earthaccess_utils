import earthaccess_utils.data_structure as data_structure


test_dict = {
    "user": {
        "id": 123,
        "name": "John Doe",
        "profile": {
            "age": 30,
            "address": {
                "street": "123 Main St",
                "city": "Anytown",
                "country": "USA"
            },
            "preferences": {
                "theme": "dark",
                "notifications": True
            }
        }
    },
    "posts": [
        {"id": 1, "title": "First post", "tags": ["python", "programming"]},
        {"id": 2, "title": "Second post", "tags": ["web", "development"]}
    ],
    "settings": {
        "privacy": "public",
        "language": "en"
    },
    "meta": {
        "created": "2024-01-01",
        "version": 1.2
    }
}


def test_print_structure():
    data_structure.print_dict_structure(test_dict)


def test_print_structure_compact():
    data_structure.print_dict_structure_compact(test_dict)
