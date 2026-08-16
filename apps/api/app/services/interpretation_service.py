from typing import Any


# =========================================================
# Clinical knowledge for commonly detected laboratory tests
# =========================================================
#
# IMPORTANT:
# This is an educational/report-interpretation layer.
# It does not diagnose diseases.
# Symptoms and associations are intentionally phrased as
# possibilities and should always be interpreted with the
# patient's history and clinician assessment.
# =========================================================

TEST_KNOWLEDGE: dict[str, dict[str, Any]] = {

    "Hemoglobin": {
        "normal": "Hemoglobin is within the provided laboratory reference range.",
        "low": {
            "explanation": (
                "Hemoglobin is below the provided reference range. "
                "This can indicate reduced oxygen-carrying capacity and may "
                "be associated with anemia, depending on the complete blood count "
                "and clinical context."
            ),
            "possible_associations": [
                "Iron deficiency",
                "Vitamin B12 or folate deficiency",
                "Blood loss",
                "Chronic medical conditions",
            ],
            "symptoms": [
                "Fatigue",
                "Weakness",
                "Shortness of breath with exertion",
                "Dizziness",
                "Pale appearance",
            ],
            "what_to_do": [
                "Review the result with a healthcare professional.",
                "Consider the other CBC indices and clinical history together.",
                "Further testing may be appropriate if the finding persists.",
            ],
            "what_not_to_do": [
                "Do not start iron or vitamin supplements solely from this result without appropriate evaluation."
            ],
            "precautions": [
                "Seek medical evaluation if symptoms are significant or worsening."
            ],
        },
        "high": {
            "explanation": (
                "Hemoglobin is above the provided reference range. "
                "The significance depends on hydration, altitude, smoking status, "
                "medical history, and other blood-count findings."
            ),
            "possible_associations": [
                "Dehydration",
                "Living at high altitude",
                "Smoking",
                "Conditions associated with increased red-cell production",
            ],
            "symptoms": [
                "Headache",
                "Dizziness",
                "Fatigue",
                "Visual disturbance",
            ],
            "what_to_do": [
                "Discuss a persistently elevated result with a healthcare professional.",
                "Consider hydration status and the rest of the CBC."
            ],
            "what_not_to_do": [
                "Do not assume that an isolated elevated value confirms a disease."
            ],
            "precautions": [
                "Urgent evaluation is appropriate for severe symptoms such as chest pain, severe shortness of breath, or neurological symptoms."
            ],
        },
    },

    "RBC Count": {
        "normal": "RBC Count is within the provided laboratory reference range.",
        "low": {
            "explanation": "The red blood cell count is below the laboratory reference range.",
            "possible_associations": [
                "Anemia",
                "Nutritional deficiencies",
                "Blood loss",
                "Chronic medical conditions",
            ],
            "symptoms": [
                "Fatigue",
                "Weakness",
                "Dizziness",
                "Shortness of breath",
            ],
            "what_to_do": [
                "Review the RBC count together with hemoglobin, hematocrit, MCV and other CBC findings.",
                "Discuss persistent abnormalities with a healthcare professional.",
            ],
            "what_not_to_do": [
                "Do not interpret this value alone as a diagnosis."
            ],
            "precautions": [
                "Seek medical evaluation if significant symptoms are present."
            ],
        },
        "high": {
            "explanation": "The red blood cell count is above the laboratory reference range.",
            "possible_associations": [
                "Dehydration",
                "Smoking",
                "High-altitude exposure",
                "Conditions causing increased red-cell production",
            ],
            "symptoms": [
                "Headache",
                "Dizziness",
                "Fatigue",
            ],
            "what_to_do": [
                "Discuss a persistent elevation with a healthcare professional.",
                "Review the complete CBC and hydration status."
            ],
            "what_not_to_do": [
                "Do not diagnose a blood disorder from this value alone."
            ],
            "precautions": [
                "Seek urgent care for severe chest pain, breathing difficulty, or neurological symptoms."
            ],
        },
    },

    "Total Leucocyte Count": {
        "normal": "Total Leucocyte Count is within the provided laboratory reference range.",
        "low": {
            "explanation": (
                "The total white blood cell count is below the provided reference range. "
                "The significance depends on which white-cell populations are reduced."
            ),
            "possible_associations": [
                "Viral infections",
                "Medication effects",
                "Nutritional deficiencies",
                "Bone-marrow disorders",
                "Some chronic illnesses",
            ],
            "symptoms": [
                "Fever",
                "Frequent infections",
                "Mouth ulcers",
                "Unusual weakness",
            ],
            "what_to_do": [
                "Review the differential white blood cell counts.",
                "Discuss persistent or significant reductions with a healthcare professional."
            ],
            "what_not_to_do": [
                "Do not assume that a low count automatically means a serious disease."
            ],
            "precautions": [
                "Fever with a significantly low white blood cell count requires prompt medical evaluation."
            ],
        },
        "high": {
            "explanation": (
                "Total Leucocyte Count is above the provided reference range. "
                "An elevated white blood cell count can occur for several reasons "
                "and should be interpreted with the differential count and symptoms."
            ),
            "possible_associations": [
                "Recent infection",
                "Inflammation",
                "Physical stress",
                "Medication effects",
                "Smoking",
            ],
            "symptoms": [
                "Fever",
                "Fatigue",
                "Pain or inflammation",
                "Other symptoms related to the underlying condition",
            ],
            "what_to_do": [
                "Review the differential count and clinical symptoms.",
                "Discuss persistent elevation with a healthcare professional."
            ],
            "what_not_to_do": [
                "Do not use the white blood cell count alone to identify the cause of an infection."
            ],
            "precautions": [
                "Seek medical attention for persistent high fever or significant deterioration."
            ],
        },
    },

    "Platelet Count": {
        "normal": "Platelet Count is within the provided laboratory reference range.",
        "low": {
            "explanation": (
                "Platelet Count is below the provided laboratory reference range. "
                "Lower platelet levels can increase bleeding risk depending on how low "
                "the count is and why it is reduced."
            ),
            "possible_associations": [
                "Recent viral illness",
                "Medication effects",
                "Nutritional deficiencies",
                "Reduced platelet production",
                "Increased platelet destruction",
            ],
            "symptoms": [
                "Easy bruising",
                "Nosebleeds",
                "Bleeding gums",
                "Small red or purple skin spots",
                "Prolonged bleeding",
            ],
            "what_to_do": [
                "Review the result with a healthcare professional.",
                "Check whether the platelet count remains low on repeat testing when appropriate.",
                "Review medications and other blood-count results with a clinician."
            ],
            "what_not_to_do": [
                "Do not stop prescribed medication without medical advice.",
                "Avoid self-treatment based only on this laboratory result."
            ],
            "precautions": [
                "Significant or unexplained bleeding requires prompt medical assessment."
            ],
        },
        "high": {
            "explanation": (
                "Platelet Count is above the provided laboratory reference range. "
                "The cause can be temporary or related to an underlying condition."
            ),
            "possible_associations": [
                "Recent infection or inflammation",
                "Iron deficiency",
                "Recovery after blood loss",
                "Other reactive conditions",
            ],
            "symptoms": [
                "Often no symptoms",
                "Headache",
                "Dizziness",
                "Unusual circulation-related symptoms in some cases",
            ],
            "what_to_do": [
                "Review the result with a healthcare professional if it persists.",
                "Interpret it together with the CBC and clinical history."
            ],
            "what_not_to_do": [
                "Do not take blood-thinning medication solely because the platelet count is high."
            ],
            "precautions": [
                "Seek urgent care for chest pain, sudden weakness, severe headache, or other acute neurological symptoms."
            ],
        },
    },

    "Packed Cell Volume (PCV)": {
        "normal": "Packed Cell Volume (PCV) is within the provided laboratory reference range.",
        "low": {
            "explanation": "PCV/hematocrit is below the provided laboratory reference range.",
            "possible_associations": [
                "Anemia",
                "Blood loss",
                "Nutritional deficiencies",
                "Overhydration",
            ],
            "symptoms": [
                "Fatigue",
                "Weakness",
                "Dizziness",
                "Shortness of breath",
            ],
            "what_to_do": [
                "Review PCV together with hemoglobin and RBC indices.",
                "Discuss persistent abnormalities with a healthcare professional."
            ],
            "what_not_to_do": [
                "Do not diagnose anemia from PCV alone."
            ],
            "precautions": [
                "Seek medical evaluation if significant symptoms are present."
            ],
        },
        "high": {
            "explanation": "PCV/hematocrit is above the provided laboratory reference range.",
            "possible_associations": [
                "Dehydration",
                "High-altitude exposure",
                "Smoking",
                "Increased red-cell production",
            ],
            "symptoms": [
                "Headache",
                "Dizziness",
                "Fatigue",
            ],
            "what_to_do": [
                "Review hydration status and the rest of the CBC.",
                "Discuss persistent elevation with a healthcare professional."
            ],
            "what_not_to_do": [
                "Do not assume an isolated high PCV confirms a specific condition."
            ],
            "precautions": [
                "Seek urgent assessment for severe chest pain, breathing difficulty, or neurological symptoms."
            ],
        },
    },

    "MCH": {
        "normal": "MCH is within the provided laboratory reference range.",
        "low": {
            "explanation": "MCH is below the provided laboratory reference range and may indicate that red cells contain less hemoglobin than expected.",
            "possible_associations": [
                "Iron deficiency",
                "Some forms of anemia",
                "Thalassemia-related patterns",
            ],
            "symptoms": [
                "Fatigue",
                "Weakness",
                "Pale appearance",
                "Shortness of breath",
            ],
            "what_to_do": [
                "Review MCH together with MCV, MCHC, hemoglobin and RBC count.",
                "Discuss persistent abnormalities with a healthcare professional."
            ],
            "what_not_to_do": [
                "Do not start iron treatment without appropriate evaluation."
            ],
            "precautions": [
                "Consider further evaluation if the abnormality persists."
            ],
        },
        "high": {
            "explanation": "MCH is above the provided laboratory reference range and should be interpreted with the other red-cell indices.",
            "possible_associations": [
                "Macrocytic red-cell patterns",
                "Vitamin B12 or folate deficiency",
                "Some liver or thyroid-related conditions",
            ],
            "symptoms": [
                "Fatigue",
                "Weakness",
                "Pale appearance",
            ],
            "what_to_do": [
                "Review MCH together with MCV and hemoglobin.",
                "Discuss persistent abnormalities with a healthcare professional."
            ],
            "what_not_to_do": [
                "Do not diagnose a vitamin deficiency from MCH alone."
            ],
            "precautions": [
                "Further evaluation may be appropriate if multiple red-cell indices are abnormal."
            ],
        },
    },

    "MCV": {
        "normal": "MCV is within the provided laboratory reference range.",
        "low": {
            "explanation": "MCV is below the provided reference range, indicating that the average red-cell size is smaller than expected.",
            "possible_associations": [
                "Iron deficiency",
                "Thalassemia trait",
                "Some chronic conditions",
            ],
            "symptoms": [
                "Fatigue",
                "Weakness",
                "Dizziness",
                "Shortness of breath",
            ],
            "what_to_do": [
                "Review MCV together with hemoglobin, MCH, RBC count and RDW.",
                "Discuss persistent abnormalities with a healthcare professional."
            ],
            "what_not_to_do": [
                "Do not assume iron deficiency without appropriate evaluation."
            ],
            "precautions": [
                "Further testing may be required to determine the cause."
            ],
        },
        "high": {
            "explanation": "MCV is above the provided reference range, indicating larger-than-expected red blood cells.",
            "possible_associations": [
                "Vitamin B12 deficiency",
                "Folate deficiency",
                "Alcohol-related effects",
                "Liver disease",
                "Some medications",
            ],
            "symptoms": [
                "Fatigue",
                "Weakness",
                "Pale appearance",
                "Numbness or tingling in some vitamin deficiencies",
            ],
            "what_to_do": [
                "Review MCV with hemoglobin and other red-cell indices.",
                "Discuss persistent abnormalities with a healthcare professional."
            ],
            "what_not_to_do": [
                "Do not start high-dose supplements without identifying the cause."
            ],
            "precautions": [
                "Neurological symptoms should be discussed promptly with a healthcare professional."
            ],
        },
    },

    "MCHC": {
        "normal": "MCHC is within the provided laboratory reference range.",
        "low": {
            "explanation": "MCHC is below the provided reference range and may indicate reduced hemoglobin concentration within red cells.",
            "possible_associations": [
                "Iron deficiency",
                "Hypochromic anemia",
            ],
            "symptoms": [
                "Fatigue",
                "Weakness",
                "Dizziness",
                "Shortness of breath",
            ],
            "what_to_do": [
                "Review MCHC with MCV, MCH, hemoglobin and RDW.",
                "Discuss persistent abnormalities with a healthcare professional."
            ],
            "what_not_to_do": [
                "Do not diagnose iron deficiency from MCHC alone."
            ],
            "precautions": [
                "Further evaluation may be appropriate if several CBC indices are abnormal."
            ],
        },
        "high": {
            "explanation": "MCHC is above the provided reference range and should be interpreted with the rest of the red-cell indices.",
            "possible_associations": [
                "Certain red-cell disorders",
                "Laboratory or sample-related variation",
            ],
            "symptoms": [
                "Symptoms depend on the underlying cause.",
            ],
            "what_to_do": [
                "Review the value with the other CBC parameters.",
                "Consider repeat testing if clinically appropriate."
            ],
            "what_not_to_do": [
                "Do not diagnose a blood disorder from MCHC alone."
            ],
            "precautions": [
                "Discuss persistent or markedly abnormal results with a healthcare professional."
            ],
        },
    },

    "RDW-CV": {
        "normal": "RDW-CV is within the provided laboratory reference range.",
        "low": {
            "explanation": "RDW-CV is below the provided laboratory reference range. A mildly low RDW is often less clinically significant when other CBC findings are normal.",
            "possible_associations": [
                "Low variation in red-cell size",
                "Normal biological variation",
            ],
            "symptoms": [],
            "what_to_do": [
                "Interpret RDW-CV together with hemoglobin and other red-cell indices."
            ],
            "what_not_to_do": [
                "Do not diagnose a condition from a mildly low RDW alone."
            ],
            "precautions": [
                "Focus on the overall CBC pattern rather than this value in isolation."
            ],
        },
        "high": {
            "explanation": "RDW-CV is above the provided reference range, indicating increased variation in red-cell size.",
            "possible_associations": [
                "Iron deficiency",
                "Vitamin B12 or folate deficiency",
                "Mixed nutritional deficiencies",
                "Recovery from blood loss",
            ],
            "symptoms": [
                "Fatigue",
                "Weakness",
                "Dizziness",
            ],
            "what_to_do": [
                "Review RDW together with MCV, hemoglobin and other CBC findings.",
                "Discuss persistent abnormalities with a healthcare professional."
            ],
            "what_not_to_do": [
                "Do not diagnose a nutritional deficiency from RDW alone."
            ],
            "precautions": [
                "Consider further evaluation when multiple red-cell indices are abnormal."
            ],
        },
    },

    "RDW-SD": {
        "normal": "RDW-SD is within the provided laboratory reference range.",
        "low": {
            "explanation": "RDW-SD is below the provided laboratory reference range.",
            "possible_associations": [
                "Low variation in red-cell size",
                "Normal biological variation",
            ],
            "symptoms": [],
            "what_to_do": [
                "Interpret this value together with the complete red-cell profile."
            ],
            "what_not_to_do": [
                "Do not diagnose a condition from RDW-SD alone."
            ],
            "precautions": [
                "Consider the complete CBC rather than an isolated RDW result."
            ],
        },
        "high": {
            "explanation": "RDW-SD is above the provided laboratory reference range, indicating increased variation in red-cell size.",
            "possible_associations": [
                "Iron deficiency",
                "Vitamin B12 or folate deficiency",
                "Mixed nutritional deficiencies",
                "Recent blood loss or recovery",
            ],
            "symptoms": [
                "Fatigue",
                "Weakness",
                "Dizziness",
            ],
            "what_to_do": [
                "Review RDW-SD together with MCV, MCH, hemoglobin and RDW-CV.",
                "Discuss persistent or significant abnormalities with a healthcare professional."
            ],
            "what_not_to_do": [
                "Do not diagnose anemia or a nutritional deficiency from RDW-SD alone."
            ],
            "precautions": [
                "Look for a consistent pattern across the CBC before drawing conclusions."
            ],
        },
    },

    "MPV": {
        "normal": "MPV is within the provided laboratory reference range.",
        "low": {
            "explanation": "MPV is below the provided reference range and describes the average size of circulating platelets.",
            "possible_associations": [
                "Reduced platelet production",
                "Some inflammatory or hematological conditions",
            ],
            "symptoms": [
                "Often no symptoms from MPV alone",
            ],
            "what_to_do": [
                "Interpret MPV together with the platelet count.",
                "Discuss persistent abnormalities with a healthcare professional."
            ],
            "what_not_to_do": [
                "Do not diagnose a platelet disorder from MPV alone."
            ],
            "precautions": [
                "Pay particular attention if platelet count is also abnormal."
            ],
        },
        "high": {
            "explanation": "MPV is above the provided reference range and indicates larger average platelet size.",
            "possible_associations": [
                "Increased platelet turnover",
                "Recovery after platelet loss",
                "Inflammatory conditions",
            ],
            "symptoms": [
                "Often no symptoms from MPV alone",
            ],
            "what_to_do": [
                "Interpret MPV together with platelet count and the rest of the CBC.",
                "Discuss persistent abnormalities with a healthcare professional."
            ],
            "what_not_to_do": [
                "Do not diagnose a platelet disorder from MPV alone."
            ],
            "precautions": [
                "Consider the overall platelet pattern."
            ],
        },
    },

    "Neutrophils": {
        "normal": "Neutrophils is within the provided laboratory reference range.",
        "low": {
            "explanation": "Neutrophils are below the provided reference range. The absolute neutrophil count is particularly important when assessing infection risk.",
            "possible_associations": [
                "Viral infections",
                "Medication effects",
                "Nutritional deficiencies",
                "Bone-marrow disorders",
            ],
            "symptoms": [
                "Fever",
                "Frequent infections",
                "Mouth ulcers",
            ],
            "what_to_do": [
                "Review the absolute neutrophil count.",
                "Discuss significant or persistent reductions with a healthcare professional."
            ],
            "what_not_to_do": [
                "Do not interpret the percentage alone without considering the absolute count."
            ],
            "precautions": [
                "Fever with significant neutropenia requires prompt medical assessment."
            ],
        },
        "high": {
            "explanation": "Neutrophils are above the provided reference range and may increase with infection, inflammation, stress, or other conditions.",
            "possible_associations": [
                "Bacterial infection",
                "Inflammation",
                "Physical stress",
                "Medication effects",
                "Smoking",
            ],
            "symptoms": [
                "Fever",
                "Pain",
                "Inflammation",
                "Fatigue",
            ],
            "what_to_do": [
                "Interpret neutrophils with the total WBC count and symptoms.",
                "Discuss persistent elevation with a healthcare professional."
            ],
            "what_not_to_do": [
                "Do not assume a bacterial infection from neutrophils alone."
            ],
            "precautions": [
                "Persistent fever or worsening symptoms should be medically assessed."
            ],
        },
    },

    "Lymphocytes": {
        "normal": "Lymphocytes is within the provided laboratory reference range.",
        "low": {
            "explanation": "Lymphocytes are below the provided laboratory reference range. The absolute lymphocyte count helps determine the significance.",
            "possible_associations": [
                "Recent illness",
                "Medication effects",
                "Stress responses",
                "Some chronic conditions",
            ],
            "symptoms": [
                "Often no specific symptoms",
                "Increased susceptibility to some infections when significantly reduced",
            ],
            "what_to_do": [
                "Review the absolute lymphocyte count.",
                "Discuss persistent or marked reductions with a healthcare professional."
            ],
            "what_not_to_do": [
                "Do not diagnose immune deficiency from a single lymphocyte result."
            ],
            "precautions": [
                "Seek medical attention for recurrent or severe infections."
            ],
        },
        "high": {
            "explanation": "Lymphocytes are above the provided laboratory reference range and can increase in several reactive conditions.",
            "possible_associations": [
                "Viral infections",
                "Recovery from infection",
                "Some inflammatory conditions",
            ],
            "symptoms": [
                "Fever",
                "Fatigue",
                "Swollen lymph nodes",
                "Symptoms related to an underlying infection",
            ],
            "what_to_do": [
                "Interpret the result with total WBC and other differential counts.",
                "Discuss persistent elevations with a healthcare professional."
            ],
            "what_not_to_do": [
                "Do not diagnose a specific infection from lymphocytes alone."
            ],
            "precautions": [
                "Persistent unexplained abnormalities should be evaluated."
            ],
        },
    },

    "Eosinophils": {
        "normal": "Eosinophils is within the provided laboratory reference range.",
        "low": {
            "explanation": "Eosinophils are below the provided laboratory reference range. Mild isolated reductions are often not clinically significant.",
            "possible_associations": [
                "Stress response",
                "Medication effects",
                "Normal biological variation",
            ],
            "symptoms": [],
            "what_to_do": [
                "Interpret the result with the complete blood count."
            ],
            "what_not_to_do": [
                "Do not diagnose a condition from a mildly low eosinophil count alone."
            ],
            "precautions": [],
        },
        "high": {
            "explanation": "Eosinophils are above the provided reference range and can be associated with allergic, parasitic, or other inflammatory conditions.",
            "possible_associations": [
                "Allergic conditions",
                "Asthma",
                "Parasitic infections",
                "Some medication reactions",
            ],
            "symptoms": [
                "Itching",
                "Skin rash",
                "Wheezing",
                "Allergy symptoms",
                "Abdominal symptoms in some parasitic infections",
            ],
            "what_to_do": [
                "Review symptoms, medication history and exposure history.",
                "Discuss persistent or significant elevation with a healthcare professional."
            ],
            "what_not_to_do": [
                "Do not assume that an elevated eosinophil count proves a parasitic infection."
            ],
            "precautions": [
                "Persistent unexplained elevation warrants clinical evaluation."
            ],
        },
    },

    "Monocytes": {
        "normal": "Monocytes is within the provided laboratory reference range.",
        "low": {
            "explanation": "Monocytes are below the provided reference range. Mild isolated reductions are often interpreted in the context of the complete CBC.",
            "possible_associations": [
                "Medication effects",
                "Stress response",
                "Normal biological variation",
            ],
            "symptoms": [],
            "what_to_do": [
                "Interpret this result together with total WBC and other differential counts."
            ],
            "what_not_to_do": [
                "Do not diagnose a disease from an isolated low monocyte value."
            ],
            "precautions": [],
        },
        "high": {
            "explanation": "Monocytes are above the provided reference range and may increase during recovery from infection or with inflammatory conditions.",
            "possible_associations": [
                "Recent infection",
                "Chronic inflammation",
                "Recovery phase of some infections",
            ],
            "symptoms": [
                "Fatigue",
                "Fever",
                "Symptoms related to an underlying inflammatory or infectious process",
            ],
            "what_to_do": [
                "Interpret monocytes with the complete differential count.",
                "Discuss persistent elevation with a healthcare professional."
            ],
            "what_not_to_do": [
                "Do not diagnose a specific infection from monocytes alone."
            ],
            "precautions": [
                "Persistent unexplained abnormalities should be evaluated."
            ],
        },
    },

    "Basophils": {
        "normal": "Basophils is within the provided laboratory reference range.",
        "low": {
            "explanation": "Basophils are below the provided reference range. Low basophils are generally less clinically significant when isolated.",
            "possible_associations": [
                "Stress response",
                "Medication effects",
                "Normal biological variation",
            ],
            "symptoms": [],
            "what_to_do": [
                "Interpret the value together with the complete CBC."
            ],
            "what_not_to_do": [
                "Do not diagnose a condition from an isolated low basophil count."
            ],
            "precautions": [],
        },
        "high": {
            "explanation": "Basophils are above the provided reference range and can occur with allergic or inflammatory conditions.",
            "possible_associations": [
                "Allergic conditions",
                "Chronic inflammation",
                "Some endocrine or hematological conditions",
            ],
            "symptoms": [
                "Itching",
                "Skin symptoms",
                "Allergy symptoms",
            ],
            "what_to_do": [
                "Review the result with the rest of the differential count.",
                "Discuss persistent elevation with a healthcare professional."
            ],
            "what_not_to_do": [
                "Do not diagnose a specific condition from basophils alone."
            ],
            "precautions": [
                "Persistent marked elevation requires appropriate clinical evaluation."
            ],
        },
    },

    "Absolute Neutrophils": {
        "normal": "Absolute Neutrophil Count is within the provided laboratory reference range.",
        "low": {
            "explanation": "The absolute neutrophil count is below the provided laboratory reference range. The degree of reduction is important when assessing infection risk.",
            "possible_associations": [
                "Viral infections",
                "Medication effects",
                "Nutritional deficiencies",
                "Bone-marrow disorders",
            ],
            "symptoms": [
                "Fever",
                "Recurrent infections",
                "Mouth ulcers",
            ],
            "what_to_do": [
                "Discuss the result promptly with a healthcare professional if substantially reduced.",
                "Review medication and clinical history."
            ],
            "what_not_to_do": [
                "Do not stop medication without medical advice."
            ],
            "precautions": [
                "Fever with significant neutropenia requires prompt medical attention."
            ],
        },
        "high": {
            "explanation": "Absolute Neutrophil Count is above the provided reference range.",
            "possible_associations": [
                "Infection",
                "Inflammation",
                "Physical stress",
                "Medication effects",
            ],
            "symptoms": [
                "Fever",
                "Pain",
                "Inflammation",
            ],
            "what_to_do": [
                "Interpret the count with total WBC and symptoms.",
                "Discuss persistent elevation with a healthcare professional."
            ],
            "what_not_to_do": [
                "Do not assume a specific infection from this value alone."
            ],
            "precautions": [
                "Evaluate persistent or marked abnormalities."
            ],
        },
    },

    "Absolute Lymphocytes": {
        "normal": "Absolute Lymphocyte Count is within the provided laboratory reference range.",
        "low": {
            "explanation": "Absolute Lymphocyte Count is below the provided laboratory reference range.",
            "possible_associations": [
                "Recent infection",
                "Medication effects",
                "Stress responses",
                "Some chronic conditions",
            ],
            "symptoms": [
                "Frequent infections",
                "Fever",
                "Fatigue",
            ],
            "what_to_do": [
                "Discuss persistent or marked reductions with a healthcare professional.",
                "Review the complete blood count and clinical history."
            ],
            "what_not_to_do": [
                "Do not diagnose immune deficiency from this result alone."
            ],
            "precautions": [
                "Recurrent or severe infections warrant medical evaluation."
            ],
        },
        "high": {
            "explanation": "Absolute Lymphocyte Count is above the provided laboratory reference range.",
            "possible_associations": [
                "Viral infection",
                "Recovery from infection",
                "Some inflammatory conditions",
            ],
            "symptoms": [
                "Fever",
                "Fatigue",
                "Swollen lymph nodes",
            ],
            "what_to_do": [
                "Interpret this value with total WBC and the differential count.",
                "Discuss persistent elevation with a healthcare professional."
            ],
            "what_not_to_do": [
                "Do not diagnose an infection from this value alone."
            ],
            "precautions": [
                "Persistent unexplained elevation should be evaluated."
            ],
        },
    },

    "Absolute Eosinophils": {
        "normal": "Absolute Eosinophil Count is within the provided laboratory reference range.",
        "low": {
            "explanation": "Absolute Eosinophil Count is below the provided laboratory reference range. Mild isolated reductions are often not clinically significant.",
            "possible_associations": [
                "Stress response",
                "Medication effects",
                "Normal biological variation",
            ],
            "symptoms": [],
            "what_to_do": [
                "Interpret with the complete blood count."
            ],
            "what_not_to_do": [
                "Do not diagnose a disease from an isolated low result."
            ],
            "precautions": [],
        },
        "high": {
            "explanation": "Absolute Eosinophil Count is above the provided laboratory reference range.",
            "possible_associations": [
                "Allergic conditions",
                "Asthma",
                "Parasitic infections",
                "Medication reactions",
            ],
            "symptoms": [
                "Itching",
                "Rash",
                "Wheezing",
                "Allergy symptoms",
            ],
            "what_to_do": [
                "Review allergy, medication and exposure history.",
                "Discuss persistent elevation with a healthcare professional."
            ],
            "what_not_to_do": [
                "Do not assume a parasitic infection from eosinophilia alone."
            ],
            "precautions": [
                "Persistent or marked elevation requires appropriate evaluation."
            ],
        },
    },

    "Absolute Monocytes": {
        "normal": "Absolute Monocyte Count is within the provided laboratory reference range.",
        "low": {
            "explanation": "Absolute Monocyte Count is below the provided laboratory reference range.",
            "possible_associations": [
                "Medication effects",
                "Stress response",
                "Normal biological variation",
            ],
            "symptoms": [],
            "what_to_do": [
                "Interpret the result with the complete blood count."
            ],
            "what_not_to_do": [
                "Do not diagnose a disease from this result alone."
            ],
            "precautions": [],
        },
        "high": {
            "explanation": "Absolute Monocyte Count is above the provided laboratory reference range.",
            "possible_associations": [
                "Recent infection",
                "Chronic inflammation",
                "Recovery from infection",
            ],
            "symptoms": [
                "Fever",
                "Fatigue",
                "Inflammatory symptoms",
            ],
            "what_to_do": [
                "Review the complete differential count.",
                "Discuss persistent elevation with a healthcare professional."
            ],
            "what_not_to_do": [
                "Do not diagnose a specific infection from this value alone."
            ],
            "precautions": [
                "Persistent unexplained elevation should be evaluated."
            ],
        },
    },

    "Absolute Basophil Count": {
        "normal": "Absolute Basophil Count is within the provided laboratory reference range.",
        "low": {
            "explanation": "Absolute Basophil Count is below the provided laboratory reference range. An isolated low result is generally interpreted cautiously.",
            "possible_associations": [
                "Stress response",
                "Medication effects",
                "Normal biological variation",
            ],
            "symptoms": [],
            "what_to_do": [
                "Interpret this result with the complete CBC."
            ],
            "what_not_to_do": [
                "Do not diagnose a condition from this value alone."
            ],
            "precautions": [],
        },
        "high": {
            "explanation": "Absolute Basophil Count is above the provided laboratory reference range.",
            "possible_associations": [
                "Allergic conditions",
                "Inflammation",
                "Some hematological conditions",
            ],
            "symptoms": [
                "Allergy symptoms",
                "Itching",
                "Skin symptoms",
            ],
            "what_to_do": [
                "Review the complete blood count and clinical history.",
                "Discuss persistent elevation with a healthcare professional."
            ],
            "what_not_to_do": [
                "Do not diagnose a blood disorder from this result alone."
            ],
            "precautions": [
                "Persistent marked elevation requires clinical evaluation."
            ],
        },
    },
}


# =========================================================
# Generic fallback
# =========================================================

def generic_interpretation(
    test_name: str,
    status: str,
) -> dict[str, Any]:
    """Safe fallback for tests not yet in the knowledge base."""

    if status == "LOW":
        return {
            "explanation": (
                f"{test_name} is below the provided laboratory reference range. "
                "The significance depends on the complete report and clinical context."
            ),
            "possible_associations": [
                "Multiple possible causes exist.",
                "The result should be interpreted with related laboratory findings.",
            ],
            "symptoms": [
                "Symptoms depend on the underlying cause.",
                "Some people may have no symptoms.",
            ],
            "what_to_do": [
                "Review the result with a qualified healthcare professional.",
                "Consider the complete report rather than this value alone.",
            ],
            "what_not_to_do": [
                "Do not use this result alone to diagnose a disease.",
                "Do not start or stop medication based only on this result.",
            ],
            "precautions": [
                "Follow up if the abnormality persists or symptoms develop."
            ],
        }

    if status == "HIGH":
        return {
            "explanation": (
                f"{test_name} is above the provided laboratory reference range. "
                "The significance depends on the complete report and clinical context."
            ),
            "possible_associations": [
                "Multiple possible causes exist.",
                "The result should be interpreted with related laboratory findings.",
            ],
            "symptoms": [
                "Symptoms depend on the underlying cause.",
                "Some people may have no symptoms.",
            ],
            "what_to_do": [
                "Review the result with a qualified healthcare professional.",
                "Consider the complete report rather than this value alone.",
            ],
            "what_not_to_do": [
                "Do not use this result alone to diagnose a disease.",
                "Do not start or stop medication based only on this result.",
            ],
            "precautions": [
                "Follow up if the abnormality persists or symptoms develop."
            ],
        }

    return {
        "explanation": (
            f"{test_name} could not be reliably interpreted from the extracted data."
        ),
        "possible_associations": [],
        "symptoms": [],
        "what_to_do": [
            "Verify the value against the original laboratory report.",
            "Discuss unclear results with a healthcare professional.",
        ],
        "what_not_to_do": [
            "Do not rely on an uncertain OCR result for medical decisions."
        ],
        "precautions": [
            "Check the original report before acting on this result."
        ],
    }


# =========================================================
# Individual result interpretation
# =========================================================

def interpret_result(result: dict[str, Any]) -> dict[str, Any]:
    test_name = result.get("test_name") or "Unknown Test"
    value = result.get("value")
    status = result.get("status")
    reference_range = result.get("reference_range")
    confidence = result.get("confidence", 0)

    interpretation: dict[str, Any] = {
        "test_name": test_name,
        "value": value,
        "unit": result.get("unit"),
        "reference_range": reference_range,
        "status": status,
        "confidence": confidence,
        "needs_review": result.get(
            "needs_review",
            status == "NEEDS_REVIEW",
        ),
        "severity": "review",
        "explanation": "",
        "possible_associations": [],
        "symptoms": [],
        "what_to_do": [],
        "what_not_to_do": [],
        "precautions": [],
        "action": "",
        "raw_line": result.get("raw_line"),
    }

    # -----------------------------------------------------
    # Uncertain OCR / extraction
    # -----------------------------------------------------
    if status == "NEEDS_REVIEW" or confidence < 70:
        data = generic_interpretation(
            test_name,
            "NEEDS_REVIEW",
        )

        interpretation.update(data)

        interpretation["severity"] = "review"
        interpretation["needs_review"] = True
        interpretation["action"] = (
            "Verify the original laboratory report before relying on this result."
        )

        return interpretation

    knowledge = TEST_KNOWLEDGE.get(test_name)

    # -----------------------------------------------------
    # Normal
    # -----------------------------------------------------
    if status == "NORMAL":
        interpretation["severity"] = "normal"

        if knowledge:
            interpretation["explanation"] = knowledge.get(
                "normal",
                f"{test_name} is within the provided laboratory reference range.",
            )
        else:
            interpretation["explanation"] = (
                f"{test_name} is within the provided laboratory reference range."
            )

        interpretation["action"] = (
            "No specific action is suggested from this result alone. "
            "Continue to consider the complete report and clinical context."
        )

        interpretation["what_to_do"] = [
            "Consider this result together with the rest of the report.",
            "Continue routine healthcare follow-up as appropriate.",
        ]

        interpretation["what_not_to_do"] = [
            "Do not assume a single normal result rules out every medical condition."
        ]

        interpretation["precautions"] = [
            "Seek medical advice if significant symptoms are present despite a normal result."
        ]

        return interpretation

    # -----------------------------------------------------
    # Abnormal result
    # -----------------------------------------------------
    if knowledge:
        data = knowledge.get(status.lower())
    else:
        data = None

    if not data:
        data = generic_interpretation(
            test_name,
            status,
        )

    interpretation.update(data)

    interpretation["severity"] = "attention"

    interpretation["action"] = (
        "Review this result with a qualified healthcare professional, "
        "especially if symptoms are present or the abnormality persists."
    )

    return interpretation


# =========================================================
# Cross-test pattern analysis
# =========================================================

def build_pattern_analysis(
    results: list[dict[str, Any]],
) -> dict[str, Any]:

    by_name = {
        result.get("test_name"): result
        for result in results
    }

    findings: list[str] = []
    recommendations: list[str] = []
    attention_level = "routine"

    hemoglobin = by_name.get("Hemoglobin")
    mcv = by_name.get("MCV")
    mch = by_name.get("MCH")
    rdw = by_name.get("RDW-CV")
    platelet = by_name.get("Platelet Count")
    wbc = by_name.get("Total Leucocyte Count")
    neutrophils = by_name.get("Absolute Neutrophils")
    lymphocytes = by_name.get("Absolute Lymphocytes")

    # -----------------------------------------------------
    # Red-cell pattern
    # -----------------------------------------------------
    red_cell_abnormal = any(
        item and item.get("status") in {"LOW", "HIGH"}
        for item in (hemoglobin, mcv, mch, rdw)
    )

    if red_cell_abnormal:
        findings.append(
            "One or more red-cell parameters are outside the provided reference ranges."
        )
        recommendations.append(
            "Interpret hemoglobin, MCV, MCH, MCHC and RDW together rather than in isolation."
        )
        attention_level = "attention"

    # -----------------------------------------------------
    # Platelet pattern
    # -----------------------------------------------------
    if platelet and platelet.get("status") in {"LOW", "HIGH"}:
        findings.append(
            "The platelet count is outside the provided laboratory reference range."
        )
        recommendations.append(
            "Review platelet count together with MPV and the clinical context."
        )
        attention_level = "attention"

    # -----------------------------------------------------
    # White-cell pattern
    # -----------------------------------------------------
    if wbc and wbc.get("status") in {"LOW", "HIGH"}:
        findings.append(
            "The total white blood cell count is outside the provided reference range."
        )
        recommendations.append(
            "Interpret the total WBC count together with the differential and absolute counts."
        )
        attention_level = "attention"

    if neutrophils and neutrophils.get("status") in {"LOW", "HIGH"}:
        findings.append(
            "The absolute neutrophil count is outside the provided reference range."
        )
        recommendations.append(
            "The absolute neutrophil count should be considered when assessing infection-related risk."
        )
        attention_level = "attention"

    if lymphocytes and lymphocytes.get("status") in {"LOW", "HIGH"}:
        findings.append(
            "The absolute lymphocyte count is outside the provided reference range."
        )
        recommendations.append(
            "Interpret the absolute lymphocyte count with the complete white-cell differential."
        )
        attention_level = "attention"

    # -----------------------------------------------------
    # Review findings
    # -----------------------------------------------------
    review_count = sum(
        1
        for result in results
        if result.get("needs_review")
    )

    if review_count:
        findings.append(
            f"{review_count} result(s) require verification because of extraction or validation uncertainty."
        )
        recommendations.append(
            "Compare every flagged result with the original laboratory report."
        )

    if not findings:
        findings.append(
            "The analyzed laboratory values are within their provided reference ranges."
        )

    if not recommendations:
        recommendations.append(
            "Continue to interpret the report in the context of symptoms, medical history and clinical examination."
        )

    return {
        "attention_level": attention_level,
        "key_findings": findings,
        "recommendations": recommendations,
    }


# =========================================================
# Overall report interpretation
# =========================================================

def build_overall_summary(
    results: list[dict[str, Any]],
    pattern_analysis: dict[str, Any],
) -> dict[str, Any]:

    normal = sum(
        1 for r in results if r.get("status") == "NORMAL"
    )

    low = sum(
        1 for r in results if r.get("status") == "LOW"
    )

    high = sum(
        1 for r in results if r.get("status") == "HIGH"
    )

    review = sum(
        1 for r in results if r.get("needs_review")
    )

    abnormal = low + high

    if review:
        headline = (
            "Some extracted results require verification against the original report."
        )
        severity = "review"
    elif abnormal:
        headline = (
            f"{abnormal} laboratory result(s) are outside the provided reference ranges."
        )
        severity = "attention"
    else:
        headline = (
            "The analyzed laboratory results are within the provided reference ranges."
        )
        severity = "normal"

    return {
        "headline": headline,
        "severity": severity,
        "normal_results": normal,
        "abnormal_results": abnormal,
        "results_needing_review": review,
        "key_findings": pattern_analysis["key_findings"],
        "recommendations": pattern_analysis["recommendations"],
        "general_precautions": [
            "Laboratory reference ranges vary between laboratories and patient populations.",
            "Laboratory results should be interpreted together with symptoms, medical history and clinical examination.",
            "Do not start, stop or change medication based solely on this automated report interpretation.",
            "Any result marked for review should be checked against the original laboratory report.",
        ],
        "when_to_seek_care": [
            "Seek urgent medical care for severe or rapidly worsening symptoms.",
            "Seek prompt medical evaluation for significant unexplained bleeding, severe breathing difficulty, chest pain, fainting, or severe neurological symptoms.",
            "Contact a healthcare professional when an abnormal result persists or is associated with concerning symptoms.",
        ],
    }


# =========================================================
# Complete report interpretation
# =========================================================

def interpret_report(
    results: list[dict[str, Any]],
) -> dict[str, Any]:

    interpreted = [
        interpret_result(result)
        for result in results
    ]

    normal_count = sum(
        1
        for result in interpreted
        if result["status"] == "NORMAL"
    )

    low_count = sum(
        1
        for result in interpreted
        if result["status"] == "LOW"
    )

    high_count = sum(
        1
        for result in interpreted
        if result["status"] == "HIGH"
    )

    review_count = sum(
        1
        for result in interpreted
        if result["needs_review"]
    )

    pattern_analysis = build_pattern_analysis(
        interpreted
    )

    overall = build_overall_summary(
        interpreted,
        pattern_analysis,
    )

    return {
        "results": interpreted,

        "summary": {
            "total_tests": len(interpreted),
            "normal": normal_count,
            "low": low_count,
            "high": high_count,
            "needs_review": review_count,
        },

        "pattern_analysis": pattern_analysis,

        "overall": overall,

        "medical_disclaimer": (
            "This system provides automated laboratory-report information "
            "and does not diagnose disease or replace professional medical advice. "
            "OCR and interpretation errors are possible. Always verify important "
            "results against the original laboratory report and consult a qualified "
            "healthcare professional for medical decisions."
        ),
    }