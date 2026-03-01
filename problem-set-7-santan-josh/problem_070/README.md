2025-11-13 19:47:47

```diff
- FAIL
```

---

## Details


# VALIDATOR_RUNNER	1763084867	1

# TEST_CASE_VALIDATOR	1763084867	1

Total test cases: 5
Passed: 0
Failed: 5

found 5 issues:
TEST CASE FAILED: t1
input:
Password123!

expected output:
Valid
your output:
valid

TEST CASE FAILED: t2
input:
password123!

expected output:
Invalid
your output:
invalid

TEST CASE FAILED: t3
input:
Password!

expected output:
Invalid
your output:
invalid

TEST CASE FAILED: t4
input:
Pass@word9

expected output:
Valid
your output:
valid

TEST CASE FAILED: t5
input:
ALLCAPS123

expected output:
Invalid
your output:
invalid


# PYTHON_USAGE_VALIDATOR	1763084867	0

no issues found

# GITHUB_WEB_COMMIT_VALIDATOR	1763084867	0

no issues found

# CUSTOM_VALIDATOR	1763084867	0
