# String algorithms — grown by the garden one function at a time

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

from collections import Counter


def is_anagram(s, t):
    """Check if s and t are anagrams. O(n) time."""
    return Counter(s) == Counter(t)


def find_anagrams(s, p):
    """Find all start indices of p's anagrams in s. O(n) sliding window."""
    if len(p) > len(s):
        return []
    need = Counter(p)
    window = Counter(s[:len(p)])
    result = [0] if window == need else []
    for i in range(len(p), len(s)):
        ch_in, ch_out = s[i], s[i - len(p)]
        window[ch_in] += 1
        window[ch_out] -= 1
        if window[ch_out] == 0:
            del window[ch_out]
        if window == need:
            result.append(i - len(p) + 1)
    return result

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

from collections import Counter


def is_anagram(s, t):
    """Check if s and t are anagrams. O(n) time."""
    return Counter(s) == Counter(t)


def find_anagrams(s, p):
    """Find all start indices of p's anagrams in s. O(n) sliding window."""
    if len(p) > len(s):
        return []
    need = Counter(p)
    window = Counter(s[:len(p)])
    result = [0] if window == need else []
    for i in range(len(p), len(s)):
        ch_in, ch_out = s[i], s[i - len(p)]
        window[ch_in] += 1
        window[ch_out] -= 1
        if window[ch_out] == 0:
            del window[ch_out]
        if window == need:
            result.append(i - len(p) + 1)
    return result

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def z_function(s):
    """Z-array: z[i] = longest substring starting at i matching prefix. O(n)."""
    n = len(s)
    z = [0] * n; z[0] = n
    l = r = 0
    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > r:
            l, r = i, i + z[i]
    return z


def find_pattern_z(text, pattern):
    """Find all occurrences of pattern using Z-function."""
    s = pattern + '$' + text
    z = z_function(s)
    m = len(pattern)
    return [i - m - 1 for i in range(m + 1, len(s)) if z[i] == m]

def z_function(s):
    """Z-array: z[i] = longest substring starting at i matching prefix. O(n)."""
    n = len(s)
    z = [0] * n; z[0] = n
    l = r = 0
    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > r:
            l, r = i, i + z[i]
    return z


def find_pattern_z(text, pattern):
    """Find all occurrences of pattern using Z-function."""
    s = pattern + '$' + text
    z = z_function(s)
    m = len(pattern)
    return [i - m - 1 for i in range(m + 1, len(s)) if z[i] == m]

def z_function(s):
    """Z-array: z[i] = longest substring starting at i matching prefix. O(n)."""
    n = len(s)
    z = [0] * n; z[0] = n
    l = r = 0
    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > r:
            l, r = i, i + z[i]
    return z


def find_pattern_z(text, pattern):
    """Find all occurrences of pattern using Z-function."""
    s = pattern + '$' + text
    z = z_function(s)
    m = len(pattern)
    return [i - m - 1 for i in range(m + 1, len(s)) if z[i] == m]

def z_function(s):
    """Z-array: z[i] = longest substring starting at i matching prefix. O(n)."""
    n = len(s)
    z = [0] * n; z[0] = n
    l = r = 0
    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > r:
            l, r = i, i + z[i]
    return z


def find_pattern_z(text, pattern):
    """Find all occurrences of pattern using Z-function."""
    s = pattern + '$' + text
    z = z_function(s)
    m = len(pattern)
    return [i - m - 1 for i in range(m + 1, len(s)) if z[i] == m]

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

from collections import Counter


def is_anagram(s, t):
    """Check if s and t are anagrams. O(n) time."""
    return Counter(s) == Counter(t)


def find_anagrams(s, p):
    """Find all start indices of p's anagrams in s. O(n) sliding window."""
    if len(p) > len(s):
        return []
    need = Counter(p)
    window = Counter(s[:len(p)])
    result = [0] if window == need else []
    for i in range(len(p), len(s)):
        ch_in, ch_out = s[i], s[i - len(p)]
        window[ch_in] += 1
        window[ch_out] -= 1
        if window[ch_out] == 0:
            del window[ch_out]
        if window == need:
            result.append(i - len(p) + 1)
    return result

from collections import Counter


def is_anagram(s, t):
    """Check if s and t are anagrams. O(n) time."""
    return Counter(s) == Counter(t)


def find_anagrams(s, p):
    """Find all start indices of p's anagrams in s. O(n) sliding window."""
    if len(p) > len(s):
        return []
    need = Counter(p)
    window = Counter(s[:len(p)])
    result = [0] if window == need else []
    for i in range(len(p), len(s)):
        ch_in, ch_out = s[i], s[i - len(p)]
        window[ch_in] += 1
        window[ch_out] -= 1
        if window[ch_out] == 0:
            del window[ch_out]
        if window == need:
            result.append(i - len(p) + 1)
    return result

from collections import Counter


def is_anagram(s, t):
    """Check if s and t are anagrams. O(n) time."""
    return Counter(s) == Counter(t)


def find_anagrams(s, p):
    """Find all start indices of p's anagrams in s. O(n) sliding window."""
    if len(p) > len(s):
        return []
    need = Counter(p)
    window = Counter(s[:len(p)])
    result = [0] if window == need else []
    for i in range(len(p), len(s)):
        ch_in, ch_out = s[i], s[i - len(p)]
        window[ch_in] += 1
        window[ch_out] -= 1
        if window[ch_out] == 0:
            del window[ch_out]
        if window == need:
            result.append(i - len(p) + 1)
    return result

from collections import Counter


def is_anagram(s, t):
    """Check if s and t are anagrams. O(n) time."""
    return Counter(s) == Counter(t)


def find_anagrams(s, p):
    """Find all start indices of p's anagrams in s. O(n) sliding window."""
    if len(p) > len(s):
        return []
    need = Counter(p)
    window = Counter(s[:len(p)])
    result = [0] if window == need else []
    for i in range(len(p), len(s)):
        ch_in, ch_out = s[i], s[i - len(p)]
        window[ch_in] += 1
        window[ch_out] -= 1
        if window[ch_out] == 0:
            del window[ch_out]
        if window == need:
            result.append(i - len(p) + 1)
    return result

from collections import Counter


def is_anagram(s, t):
    """Check if s and t are anagrams. O(n) time."""
    return Counter(s) == Counter(t)


def find_anagrams(s, p):
    """Find all start indices of p's anagrams in s. O(n) sliding window."""
    if len(p) > len(s):
        return []
    need = Counter(p)
    window = Counter(s[:len(p)])
    result = [0] if window == need else []
    for i in range(len(p), len(s)):
        ch_in, ch_out = s[i], s[i - len(p)]
        window[ch_in] += 1
        window[ch_out] -= 1
        if window[ch_out] == 0:
            del window[ch_out]
        if window == need:
            result.append(i - len(p) + 1)
    return result

from collections import Counter


def is_anagram(s, t):
    """Check if s and t are anagrams. O(n) time."""
    return Counter(s) == Counter(t)


def find_anagrams(s, p):
    """Find all start indices of p's anagrams in s. O(n) sliding window."""
    if len(p) > len(s):
        return []
    need = Counter(p)
    window = Counter(s[:len(p)])
    result = [0] if window == need else []
    for i in range(len(p), len(s)):
        ch_in, ch_out = s[i], s[i - len(p)]
        window[ch_in] += 1
        window[ch_out] -= 1
        if window[ch_out] == 0:
            del window[ch_out]
        if window == need:
            result.append(i - len(p) + 1)
    return result

def z_function(s):
    """Z-array: z[i] = longest substring starting at i matching prefix. O(n)."""
    n = len(s)
    z = [0] * n; z[0] = n
    l = r = 0
    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > r:
            l, r = i, i + z[i]
    return z


def find_pattern_z(text, pattern):
    """Find all occurrences of pattern using Z-function."""
    s = pattern + '$' + text
    z = z_function(s)
    m = len(pattern)
    return [i - m - 1 for i in range(m + 1, len(s)) if z[i] == m]

def z_function(s):
    """Z-array: z[i] = longest substring starting at i matching prefix. O(n)."""
    n = len(s)
    z = [0] * n; z[0] = n
    l = r = 0
    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > r:
            l, r = i, i + z[i]
    return z


def find_pattern_z(text, pattern):
    """Find all occurrences of pattern using Z-function."""
    s = pattern + '$' + text
    z = z_function(s)
    m = len(pattern)
    return [i - m - 1 for i in range(m + 1, len(s)) if z[i] == m]

def z_function(s):
    """Z-array: z[i] = longest substring starting at i matching prefix. O(n)."""
    n = len(s)
    z = [0] * n; z[0] = n
    l = r = 0
    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > r:
            l, r = i, i + z[i]
    return z


def find_pattern_z(text, pattern):
    """Find all occurrences of pattern using Z-function."""
    s = pattern + '$' + text
    z = z_function(s)
    m = len(pattern)
    return [i - m - 1 for i in range(m + 1, len(s)) if z[i] == m]

def z_function(s):
    """Z-array: z[i] = longest substring starting at i matching prefix. O(n)."""
    n = len(s)
    z = [0] * n; z[0] = n
    l = r = 0
    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > r:
            l, r = i, i + z[i]
    return z


def find_pattern_z(text, pattern):
    """Find all occurrences of pattern using Z-function."""
    s = pattern + '$' + text
    z = z_function(s)
    m = len(pattern)
    return [i - m - 1 for i in range(m + 1, len(s)) if z[i] == m]

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

from collections import Counter


def is_anagram(s, t):
    """Check if s and t are anagrams. O(n) time."""
    return Counter(s) == Counter(t)


def find_anagrams(s, p):
    """Find all start indices of p's anagrams in s. O(n) sliding window."""
    if len(p) > len(s):
        return []
    need = Counter(p)
    window = Counter(s[:len(p)])
    result = [0] if window == need else []
    for i in range(len(p), len(s)):
        ch_in, ch_out = s[i], s[i - len(p)]
        window[ch_in] += 1
        window[ch_out] -= 1
        if window[ch_out] == 0:
            del window[ch_out]
        if window == need:
            result.append(i - len(p) + 1)
    return result

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_palindrome(s):
    """Check palindrome ignoring case and non-alphanumeric. O(n)."""
    filtered = [c.lower() for c in s if c.isalnum()]
    return filtered == filtered[::-1]


def longest_palindromic_substring(s):
    """Longest palindromic substring — expand around center. O(n²)."""
    def expand(l, r):
        while l >= 0 and r < len(s) and s[l] == s[r]:
            l -= 1; r += 1
        return s[l + 1:r]

    best = ''
    for i in range(len(s)):
        for sub in (expand(i, i), expand(i, i + 1)):
            if len(sub) > len(best):
                best = sub
    return best

def is_palindrome(s):
    """Check palindrome ignoring case and non-alphanumeric. O(n)."""
    filtered = [c.lower() for c in s if c.isalnum()]
    return filtered == filtered[::-1]


def longest_palindromic_substring(s):
    """Longest palindromic substring — expand around center. O(n²)."""
    def expand(l, r):
        while l >= 0 and r < len(s) and s[l] == s[r]:
            l -= 1; r += 1
        return s[l + 1:r]

    best = ''
    for i in range(len(s)):
        for sub in (expand(i, i), expand(i, i + 1)):
            if len(sub) > len(best):
                best = sub
    return best

def is_palindrome(s):
    """Check palindrome ignoring case and non-alphanumeric. O(n)."""
    filtered = [c.lower() for c in s if c.isalnum()]
    return filtered == filtered[::-1]


def longest_palindromic_substring(s):
    """Longest palindromic substring — expand around center. O(n²)."""
    def expand(l, r):
        while l >= 0 and r < len(s) and s[l] == s[r]:
            l -= 1; r += 1
        return s[l + 1:r]

    best = ''
    for i in range(len(s)):
        for sub in (expand(i, i), expand(i, i + 1)):
            if len(sub) > len(best):
                best = sub
    return best

def is_palindrome(s):
    """Check palindrome ignoring case and non-alphanumeric. O(n)."""
    filtered = [c.lower() for c in s if c.isalnum()]
    return filtered == filtered[::-1]


def longest_palindromic_substring(s):
    """Longest palindromic substring — expand around center. O(n²)."""
    def expand(l, r):
        while l >= 0 and r < len(s) and s[l] == s[r]:
            l -= 1; r += 1
        return s[l + 1:r]

    best = ''
    for i in range(len(s)):
        for sub in (expand(i, i), expand(i, i + 1)):
            if len(sub) > len(best):
                best = sub
    return best

def is_palindrome(s):
    """Check palindrome ignoring case and non-alphanumeric. O(n)."""
    filtered = [c.lower() for c in s if c.isalnum()]
    return filtered == filtered[::-1]


def longest_palindromic_substring(s):
    """Longest palindromic substring — expand around center. O(n²)."""
    def expand(l, r):
        while l >= 0 and r < len(s) and s[l] == s[r]:
            l -= 1; r += 1
        return s[l + 1:r]

    best = ''
    for i in range(len(s)):
        for sub in (expand(i, i), expand(i, i + 1)):
            if len(sub) > len(best):
                best = sub
    return best

def z_function(s):
    """Z-array: z[i] = longest substring starting at i matching prefix. O(n)."""
    n = len(s)
    z = [0] * n; z[0] = n
    l = r = 0
    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > r:
            l, r = i, i + z[i]
    return z


def find_pattern_z(text, pattern):
    """Find all occurrences of pattern using Z-function."""
    s = pattern + '$' + text
    z = z_function(s)
    m = len(pattern)
    return [i - m - 1 for i in range(m + 1, len(s)) if z[i] == m]

def z_function(s):
    """Z-array: z[i] = longest substring starting at i matching prefix. O(n)."""
    n = len(s)
    z = [0] * n; z[0] = n
    l = r = 0
    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > r:
            l, r = i, i + z[i]
    return z


def find_pattern_z(text, pattern):
    """Find all occurrences of pattern using Z-function."""
    s = pattern + '$' + text
    z = z_function(s)
    m = len(pattern)
    return [i - m - 1 for i in range(m + 1, len(s)) if z[i] == m]

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

from collections import Counter


def is_anagram(s, t):
    """Check if s and t are anagrams. O(n) time."""
    return Counter(s) == Counter(t)


def find_anagrams(s, p):
    """Find all start indices of p's anagrams in s. O(n) sliding window."""
    if len(p) > len(s):
        return []
    need = Counter(p)
    window = Counter(s[:len(p)])
    result = [0] if window == need else []
    for i in range(len(p), len(s)):
        ch_in, ch_out = s[i], s[i - len(p)]
        window[ch_in] += 1
        window[ch_out] -= 1
        if window[ch_out] == 0:
            del window[ch_out]
        if window == need:
            result.append(i - len(p) + 1)
    return result

from collections import Counter


def is_anagram(s, t):
    """Check if s and t are anagrams. O(n) time."""
    return Counter(s) == Counter(t)


def find_anagrams(s, p):
    """Find all start indices of p's anagrams in s. O(n) sliding window."""
    if len(p) > len(s):
        return []
    need = Counter(p)
    window = Counter(s[:len(p)])
    result = [0] if window == need else []
    for i in range(len(p), len(s)):
        ch_in, ch_out = s[i], s[i - len(p)]
        window[ch_in] += 1
        window[ch_out] -= 1
        if window[ch_out] == 0:
            del window[ch_out]
        if window == need:
            result.append(i - len(p) + 1)
    return result

def z_function(s):
    """Z-array: z[i] = longest substring starting at i matching prefix. O(n)."""
    n = len(s)
    z = [0] * n; z[0] = n
    l = r = 0
    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > r:
            l, r = i, i + z[i]
    return z


def find_pattern_z(text, pattern):
    """Find all occurrences of pattern using Z-function."""
    s = pattern + '$' + text
    z = z_function(s)
    m = len(pattern)
    return [i - m - 1 for i in range(m + 1, len(s)) if z[i] == m]

def z_function(s):
    """Z-array: z[i] = longest substring starting at i matching prefix. O(n)."""
    n = len(s)
    z = [0] * n; z[0] = n
    l = r = 0
    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > r:
            l, r = i, i + z[i]
    return z


def find_pattern_z(text, pattern):
    """Find all occurrences of pattern using Z-function."""
    s = pattern + '$' + text
    z = z_function(s)
    m = len(pattern)
    return [i - m - 1 for i in range(m + 1, len(s)) if z[i] == m]

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def z_function(s):
    """Z-array: z[i] = longest substring starting at i matching prefix. O(n)."""
    n = len(s)
    z = [0] * n; z[0] = n
    l = r = 0
    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > r:
            l, r = i, i + z[i]
    return z


def find_pattern_z(text, pattern):
    """Find all occurrences of pattern using Z-function."""
    s = pattern + '$' + text
    z = z_function(s)
    m = len(pattern)
    return [i - m - 1 for i in range(m + 1, len(s)) if z[i] == m]

from collections import Counter


def is_anagram(s, t):
    """Check if s and t are anagrams. O(n) time."""
    return Counter(s) == Counter(t)


def find_anagrams(s, p):
    """Find all start indices of p's anagrams in s. O(n) sliding window."""
    if len(p) > len(s):
        return []
    need = Counter(p)
    window = Counter(s[:len(p)])
    result = [0] if window == need else []
    for i in range(len(p), len(s)):
        ch_in, ch_out = s[i], s[i - len(p)]
        window[ch_in] += 1
        window[ch_out] -= 1
        if window[ch_out] == 0:
            del window[ch_out]
        if window == need:
            result.append(i - len(p) + 1)
    return result

def z_function(s):
    """Z-array: z[i] = longest substring starting at i matching prefix. O(n)."""
    n = len(s)
    z = [0] * n; z[0] = n
    l = r = 0
    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > r:
            l, r = i, i + z[i]
    return z


def find_pattern_z(text, pattern):
    """Find all occurrences of pattern using Z-function."""
    s = pattern + '$' + text
    z = z_function(s)
    m = len(pattern)
    return [i - m - 1 for i in range(m + 1, len(s)) if z[i] == m]

def z_function(s):
    """Z-array: z[i] = longest substring starting at i matching prefix. O(n)."""
    n = len(s)
    z = [0] * n; z[0] = n
    l = r = 0
    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > r:
            l, r = i, i + z[i]
    return z


def find_pattern_z(text, pattern):
    """Find all occurrences of pattern using Z-function."""
    s = pattern + '$' + text
    z = z_function(s)
    m = len(pattern)
    return [i - m - 1 for i in range(m + 1, len(s)) if z[i] == m]

def is_palindrome(s):
    """Check palindrome ignoring case and non-alphanumeric. O(n)."""
    filtered = [c.lower() for c in s if c.isalnum()]
    return filtered == filtered[::-1]


def longest_palindromic_substring(s):
    """Longest palindromic substring — expand around center. O(n²)."""
    def expand(l, r):
        while l >= 0 and r < len(s) and s[l] == s[r]:
            l -= 1; r += 1
        return s[l + 1:r]

    best = ''
    for i in range(len(s)):
        for sub in (expand(i, i), expand(i, i + 1)):
            if len(sub) > len(best):
                best = sub
    return best

def is_palindrome(s):
    """Check palindrome ignoring case and non-alphanumeric. O(n)."""
    filtered = [c.lower() for c in s if c.isalnum()]
    return filtered == filtered[::-1]


def longest_palindromic_substring(s):
    """Longest palindromic substring — expand around center. O(n²)."""
    def expand(l, r):
        while l >= 0 and r < len(s) and s[l] == s[r]:
            l -= 1; r += 1
        return s[l + 1:r]

    best = ''
    for i in range(len(s)):
        for sub in (expand(i, i), expand(i, i + 1)):
            if len(sub) > len(best):
                best = sub
    return best

def is_palindrome(s):
    """Check palindrome ignoring case and non-alphanumeric. O(n)."""
    filtered = [c.lower() for c in s if c.isalnum()]
    return filtered == filtered[::-1]


def longest_palindromic_substring(s):
    """Longest palindromic substring — expand around center. O(n²)."""
    def expand(l, r):
        while l >= 0 and r < len(s) and s[l] == s[r]:
            l -= 1; r += 1
        return s[l + 1:r]

    best = ''
    for i in range(len(s)):
        for sub in (expand(i, i), expand(i, i + 1)):
            if len(sub) > len(best):
                best = sub
    return best

def is_palindrome(s):
    """Check palindrome ignoring case and non-alphanumeric. O(n)."""
    filtered = [c.lower() for c in s if c.isalnum()]
    return filtered == filtered[::-1]


def longest_palindromic_substring(s):
    """Longest palindromic substring — expand around center. O(n²)."""
    def expand(l, r):
        while l >= 0 and r < len(s) and s[l] == s[r]:
            l -= 1; r += 1
        return s[l + 1:r]

    best = ''
    for i in range(len(s)):
        for sub in (expand(i, i), expand(i, i + 1)):
            if len(sub) > len(best):
                best = sub
    return best

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_palindrome(s):
    """Check palindrome ignoring case and non-alphanumeric. O(n)."""
    filtered = [c.lower() for c in s if c.isalnum()]
    return filtered == filtered[::-1]


def longest_palindromic_substring(s):
    """Longest palindromic substring — expand around center. O(n²)."""
    def expand(l, r):
        while l >= 0 and r < len(s) and s[l] == s[r]:
            l -= 1; r += 1
        return s[l + 1:r]

    best = ''
    for i in range(len(s)):
        for sub in (expand(i, i), expand(i, i + 1)):
            if len(sub) > len(best):
                best = sub
    return best

def is_palindrome(s):
    """Check palindrome ignoring case and non-alphanumeric. O(n)."""
    filtered = [c.lower() for c in s if c.isalnum()]
    return filtered == filtered[::-1]


def longest_palindromic_substring(s):
    """Longest palindromic substring — expand around center. O(n²)."""
    def expand(l, r):
        while l >= 0 and r < len(s) and s[l] == s[r]:
            l -= 1; r += 1
        return s[l + 1:r]

    best = ''
    for i in range(len(s)):
        for sub in (expand(i, i), expand(i, i + 1)):
            if len(sub) > len(best):
                best = sub
    return best

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def kmp_search(text, pattern):
    """KMP string search. O(n + m) time.
    Returns list of start indices where pattern occurs."""
    if not pattern:
        return list(range(len(text)))
    lps = _build_lps(pattern)
    matches, j = [], 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = lps[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            j = lps[j - 1]
    return matches


def _build_lps(p):
    lps = [0] * len(p)
    length, i = 0, 1
    while i < len(p):
        if p[i] == p[length]:
            length += 1; lps[i] = length; i += 1
        elif length:
            length = lps[length - 1]
        else:
            lps[i] = 0; i += 1
    return lps

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)

def is_valid_brackets(s):
    """Check balanced brackets. O(n) time, O(n) space."""
    stack = []
    match = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


def min_remove_to_valid(s):
    """Remove minimum parens to make string valid. O(n)."""
    open_stack, to_remove = [], set()
    for i, ch in enumerate(s):
        if ch == '(':
            open_stack.append(i)
        elif ch == ')':
            if open_stack:
                open_stack.pop()
            else:
                to_remove.add(i)
    to_remove.update(open_stack)
    return ''.join(ch for i, ch in enumerate(s) if i not in to_remove)
