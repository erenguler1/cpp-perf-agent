TEST_CASES = [
    {
        "id": 1,
        "name": "Vector by-value parameter",
        "code_file": "examples/01_vector_by_value.cpp",
        "expected_issues": [
            {
                "type": "unnecessary_copy",
                "severity": "medium"
            }
        ]
    },
    {
        "id": 2,
        "name": "Memory leak with new",
        "code_file": "examples/02_memory_leak.cpp",
        "expected_issues": [
            {   "type": "memory_leak",
                "severity": "high"
            }
        ]
    },
    {
        "id": 3,
        "name": "Different Inefficient algorithm",
        "code_file": "examples/03_inefficient_loop.cpp",
        "expected_issues": [
            {
                "type": "inefficient_algorithm",
                "severity": "high"
            }
        ]
    },
    {
        "id": 4,
        "name": "Range-based for loop",
        "code_file": "examples/04_range_for.cpp",
        "expected_issues": [
            {
                "type": "unnecessary_copy",
                "severity": "low"
            }
        ]
    },
    {
        "id": 5,
        "name": "Early return",
        "code_file": "examples/05_early_return.cpp",
        "expected_issues": [
            {
                "type": "memory_leak",
                "severity": "high"
            }
        ]
    }

]

# Gerçek C++ kodları yüzlerce satırdan oluşur. 
# Ayrıca VS Code Python dosyasında C++ kodunu sadece bir string olarak görür. 
# Bunun için kod her birinin kodunu oraya yazmak yerine her kodu cpp dosyası olarak tutup o cpp dosyasının path'ini verdim.