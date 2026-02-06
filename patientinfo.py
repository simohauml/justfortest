import json

def load_patient_data(file_path):
    """Load patient data from a JSON file."""
    with open(file_path, 'r') as file:
        data = json.load(file)
    return data

if __name__ == "__main__":
    patient_data = load_patient_data('patientinfo.json')
    print(patient_data)
