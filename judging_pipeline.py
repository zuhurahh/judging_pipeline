import random


# ── 1. GENERATE DATA ──────────────────────────────────────────────────────────
def generate_scores(n=10, low=0, high=100):
    return [random.randint(low, high) for _ in range(n)]


# ── 2. SORT (recursive merge sort) ───────────────────────────────────────────
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


# ── 3 & 4. BINARY SEARCH ─────────────────────────────────────────────────────
def binary_search(arr, target):
    low, high = 0, len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid                  # return index (rank)
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1                           # not found


# ── MAIN ──────────────────────────────────────────────────────────────────────
def main():
    print("=" * 50)
    print("    Event Judging — Search & Sort Pipeline")
    print("=" * 50)

    # Step 1: Generate
    scores = generate_scores()
    print(f"\n📋 Raw candidate scores:  {scores}")

    # Step 2: Sort
    sorted_scores = merge_sort(scores)
    print(f"📊 Sorted scores (low→high): {sorted_scores}")

    # Step 3: Ask user
    print()
    try:
        target = int(input("🔍 Enter a score to search for: ").strip())
    except ValueError:
        print("❌ Invalid input. Please enter a whole number.")
        return

    # Step 4: Binary search & output
    rank = binary_search(sorted_scores, target)

    if rank != -1:
        print(f"\n✅ Candidate with score {target} found at rank {rank + 1}.")
        print(f"   (index {rank} in 0-based sorted list)")
    else:
        print(f"\n❌ Score {target} not found in the candidate list.")
        print(f"   Available scores: {sorted_scores}")

    print("=" * 50)


main()
