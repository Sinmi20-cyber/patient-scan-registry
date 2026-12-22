# patient medical record
patient_registry = {
  "P101" : {
     "name": "Sijuade Popoola", 
     "modality": "MRI", "diagnosis": 
     "Tumor", 
     "age": 52
     },
  "P102":  {
     "name":"Tejumade Adebola",
     "modality": "CT", 
     "diagnosis": "Pneumonia",
       "age": 34
       },
  "P103":  {
     "name": "Oluremi Moseyanre",
     "modality": "MRI",
     "diagnosis": "Stroke",
     "age": 67
     },
  "P104":  {
     "name": "Ayomide Olugbenga", 
     "modality": "X-ray", 
     "diagnosis": "Fracture", 
     "age": 25
     },
  "P105":  {
     "name": "Pelumi Adebayo",
     "modality": "MRI",
     "diagnosis": "Tumor",
     "age": 45
     },
  "P106":  {
     "name": "Ifedayo Momore", 
     "modality": "CT", 
     "diagnosis": "Stroke", 
     "age": 59
     },
  "P107":  {
     "name": "Sylvia Moore", 
     "modality": "X-ray", 
     "diagnosis": "Pneumonia", 
     "age": 41
     },
  "P108":  {
     "name": "Cynthia Okafor", 
     "modality": "MRI", 
     "diagnosis": "Fracture", 
     "age": 30}
}


# identifying all MRI patients
MRI_patients = list()
patients_diagnoses = set()
for patient_id, patient_info in patient_registry.items():
    patients_diagnoses.add(patient_info['diagnosis'])
    if patient_info["modality"] == "MRI":
     MRI_patients.append(patient_info["name"])
print(MRI_patients)
print(patients_diagnoses)



