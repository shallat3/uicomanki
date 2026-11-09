import requests
import json

def get_note_ids_by_tag(tag_name):
    """
    Fetch all note IDs for cards with a specific tag using AnkiConnect.
    
    Args:
        tag_name (str): The tag to search for (e.g., "DMARDS", "soft-tissue-tumors")
    
    Returns:
        list: List of note IDs matching the tag
    """
    
    # AnkiConnect runs on localhost:8765 by default
    url = "http://localhost:8765"
    
    # Construct the query to find cards with the specific tag
    payload = {
        "action": "findNotes",
        "version": 6,
        "params": {
            "query": f"{tag_name}"
        }
    }
    
    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        
        result = response.json()
        
        # Check for errors from AnkiConnect
        if result.get("error"):
            print(f"Error from AnkiConnect: {result['error']}")
            return []
        
        note_ids = result.get("result", [])
        return note_ids
    
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to AnkiConnect. Make sure Anki is running with AnkiConnect addon installed.")
        return []
    except Exception as e:
        print(f"Error: {e}")
        return []

def file_save_nids(note_ids,tag):
    filename = f"nids/{tag}_note_ids.txt"
    with open(filename, 'w') as f:
        for note_id in note_ids:
            if note_id is not note_ids[-1]:
                f.write(f"nid:{note_id} OR ")
            else:
                f.write(f"nid:{note_id}")
    print(f"Saved to {filename}")

def main():
    # Change this to your tag name
    tag = "tag:#Joey::B7::W1::growth\_hormone"
    
    note_ids = get_note_ids_by_tag(tag.strip())
    
    if note_ids:
        print(f"\nFound {len(note_ids)} notes with tag '{tag}':")
        file_save_nids(note_ids,tag)
        
        
    else:
        print(f"No notes found with tag '{tag}'")


if __name__ == "__main__":
    main()