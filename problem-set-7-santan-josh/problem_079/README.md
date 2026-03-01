2025-11-13 19:54:04

```diff
- FAIL
```

---

## Details


# VALIDATOR_RUNNER	1763085244	1

# TEST_CASE_VALIDATOR	1763085244	1

Total test cases: 5
Passed: 0
Failed: 5

found 5 issues:
TEST CASE FAILED: t1
input:
Hello<br>World

expected output:
Hello
World
your output:
CRITICAL ERROR!

TEST CASE FAILED: t2
input:
First line<br/>Second line<br />Third line

expected output:
First line
Second line
Third line
your output:
CRITICAL ERROR!

TEST CASE FAILED: t3
input:
No line breaks here

expected output:
No line breaks here
your output:
CRITICAL ERROR!

TEST CASE FAILED: t4
input:
Multiple<br><br>consecutive<br/><br />breaks

expected output:
Multiple

consecutive

breaks
your output:
CRITICAL ERROR!

TEST CASE FAILED: t5
input:
Line 1<br>Line 2<br/>Line 3<br />Line 4

expected output:
Line 1
Line 2
Line 3
Line 4
your output:
CRITICAL ERROR!


# PYTHON_USAGE_VALIDATOR	1763085244	0

no issues found

# GITHUB_WEB_COMMIT_VALIDATOR	1763085244	0

no issues found

# CUSTOM_VALIDATOR	1763085244	0
