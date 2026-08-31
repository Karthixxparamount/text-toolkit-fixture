# text-toolkit-fixture

A handful of small, self-contained text utility functions in pure Python.

```python
from text_utils import word_count, is_palindrome, unique_words

word_count("the quick brown fox")      # 4
unique_words("a b a c b")              # ["a", "b", "c"]
```

No dependencies, no build step, no test suite — deliberately: this repo
exists as a minimal fixture for exercising a code-review agent's
"no test runner available" fallback path, not as a real project. If
you've landed here from anywhere else, that's the whole story.
