TEST_CASES = [
    {
        "id": 1,
        "name": "Vector by-value parameter",
        "code": "void process(std::vector<int> v) { ... }",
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
        "code": "int* p = new int(5); /* unutulmuş delete */",
        "expected_issues": [
            {   "type": "memory_leak",
                "severity": "high"
            }
        ]
    },
    {
        "id": 3,
        "name": "Different Inefficient algorithm",
        "code": "std::vector<int> v;for(int i = 0; i < 1000000; i++) {v.push_back(i);}",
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
        "code": "std::vector<std::string> names = {\"Eren\", \"Zeynep\"}; for(auto x : names) { /* x kopyalanıyor */ }",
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
        "code" : "int* p = new int(-5); if(*p < 0) return; delete p;",
        "expected_issues": [
            {
                "type": "memory_leak",
                "severity": "high"
            }
        ]
    }

]