import json
import os
import sys


def ensure_base_structure():
    return {
        "scopes": [
            {
                "name": "_default",
                "collections": [
                    {
                        "name": "_default"
                    }
                ]
            }
        ]
    }


def generate_json_object(extra_collections_count):
    data = ensure_base_structure()
    collections = data["scopes"][0]["collections"]

    for i in range(extra_collections_count):
        collections.append({
            "name": f"collection_{i}"
        })

    return data


def write_json_to_file(data, file_path):
    directory = os.path.dirname(file_path)
    if directory:
        os.makedirs(directory, exist_ok=True)

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


def main():
    if len(sys.argv) != 3:
        print("Usage: python generate_json.py <count> <output_file>")
        sys.exit(1)

    try:
        count = int(sys.argv[1])
        if count < 0:
            raise ValueError
    except ValueError:
        print("Error: <count> must be a non-negative integer.")
        sys.exit(1)

    output_file = sys.argv[2]

    json_data = generate_json_object(count)
    write_json_to_file(json_data, output_file)

    print(f"Successfully wrote {count} collections (+ _default) to {output_file}")


if __name__ == "__main__":
    main()

