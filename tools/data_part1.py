# -*- coding: utf-8 -*-
"""
DSA Tracker question bank - PART 1
Topics: Arrays, Strings, HashMap, HashSet, Sorting, Binary Search,
        Sliding Window, Two Pointers, Fast & Slow Pointers, Prefix Sum, Intervals

Tuple format:
 (lc_number, name, difficulty, topic, pattern, companies, frequency, sheets, premium)
 sheets  -> string containing any of: B=Blind75  N=NeetCode150  G=Grind169  S=Striver
 premium -> "P" if LeetCode Premium, else ""
"""

PART1 = [
# ============================== ARRAYS ==============================
# --- Pattern: Array Basics & In-Place Modification ---
("1480","Running Sum of 1d Array","Easy","Arrays","Array Basics & In-Place Modification","Amazon, Adobe","Medium","",""),
("485","Max Consecutive Ones","Easy","Arrays","Array Basics & In-Place Modification","Amazon, Google","Medium","S",""),
("26","Remove Duplicates from Sorted Array","Easy","Arrays","Array Basics & In-Place Modification","Amazon, Microsoft, Adobe","High","GS",""),
("27","Remove Element","Easy","Arrays","Array Basics & In-Place Modification","Amazon, Microsoft","Medium","G",""),
("283","Move Zeroes","Easy","Arrays","Array Basics & In-Place Modification","Facebook, Amazon, Bloomberg","High","NGS",""),
("88","Merge Sorted Array","Easy","Arrays","Array Basics & In-Place Modification","Amazon, Microsoft, Facebook","High","GS",""),
("66","Plus One","Easy","Arrays","Array Basics & In-Place Modification","Google, Amazon, Microsoft","Medium","G",""),
("1470","Shuffle the Array","Easy","Arrays","Array Basics & In-Place Modification","Amazon","Low","",""),
("189","Rotate Array","Medium","Arrays","Array Basics & In-Place Modification","Amazon, Microsoft, Google","High","GS",""),
("31","Next Permutation","Medium","Arrays","Array Basics & In-Place Modification","Google, Facebook, Amazon","High","NS",""),
("665","Non-decreasing Array","Medium","Arrays","Array Basics & In-Place Modification","Facebook, Google","Medium","",""),

# --- Pattern: Kadane's Algorithm / Maximum Subarray ---
("121","Best Time to Buy and Sell Stock","Easy","Arrays","Kadane's Algorithm / Max Subarray","Amazon, Microsoft, Google, Meta","High","BNGS",""),
("53","Maximum Subarray","Medium","Arrays","Kadane's Algorithm / Max Subarray","Amazon, Microsoft, LinkedIn, Google","High","BNGS",""),
("152","Maximum Product Subarray","Medium","Arrays","Kadane's Algorithm / Max Subarray","Amazon, LinkedIn, Google","High","BNGS",""),
("918","Maximum Sum Circular Subarray","Medium","Arrays","Kadane's Algorithm / Max Subarray","Amazon, Google","Medium","N",""),
("1567","Maximum Length of Subarray With Positive Product","Medium","Arrays","Kadane's Algorithm / Max Subarray","Amazon","Low","",""),
("1749","Maximum Absolute Sum of Any Subarray","Medium","Arrays","Kadane's Algorithm / Max Subarray","Google","Low","",""),

# --- Pattern: Matrix / 2D Array Manipulation ---
("867","Transpose Matrix","Easy","Arrays","Matrix / 2D Array Manipulation","Amazon","Low","",""),
("1572","Matrix Diagonal Sum","Easy","Arrays","Matrix / 2D Array Manipulation","Amazon","Low","",""),
("118","Pascal's Triangle","Easy","Arrays","Matrix / 2D Array Manipulation","Amazon, Microsoft","Medium","GS",""),
("48","Rotate Image","Medium","Arrays","Matrix / 2D Array Manipulation","Amazon, Microsoft, Apple","High","BNGS",""),
("54","Spiral Matrix","Medium","Arrays","Matrix / 2D Array Manipulation","Microsoft, Amazon, Google","High","BNGS",""),
("59","Spiral Matrix II","Medium","Arrays","Matrix / 2D Array Manipulation","Amazon, Microsoft","Medium","",""),
("73","Set Matrix Zeroes","Medium","Arrays","Matrix / 2D Array Manipulation","Amazon, Microsoft, Facebook","High","BNGS",""),
("289","Game of Life","Medium","Arrays","Matrix / 2D Array Manipulation","Google, Amazon, Dropbox","Medium","",""),
("498","Diagonal Traverse","Medium","Arrays","Matrix / 2D Array Manipulation","Facebook, Amazon","Medium","",""),

# --- Pattern: Counting, Missing & Duplicate Numbers (Cyclic Sort) ---
("268","Missing Number","Easy","Arrays","Missing & Duplicate Numbers (Cyclic Sort)","Amazon, Microsoft, Google","High","BNG",""),
("448","Find All Numbers Disappeared in an Array","Easy","Arrays","Missing & Duplicate Numbers (Cyclic Sort)","Amazon, Google","Medium","",""),
("169","Majority Element","Easy","Arrays","Missing & Duplicate Numbers (Cyclic Sort)","Amazon, Adobe, Google","High","GS",""),
("442","Find All Duplicates in an Array","Medium","Arrays","Missing & Duplicate Numbers (Cyclic Sort)","Amazon, Google","Medium","",""),
("229","Majority Element II","Medium","Arrays","Missing & Duplicate Numbers (Cyclic Sort)","Amazon, Google","Medium","S",""),
("41","First Missing Positive","Hard","Arrays","Missing & Duplicate Numbers (Cyclic Sort)","Amazon, Google, Microsoft","High","NG",""),

# --- Pattern: Partitioning & Rearrangement ---
("905","Sort Array By Parity","Easy","Arrays","Partitioning & Rearrangement","Amazon","Low","",""),
("75","Sort Colors","Medium","Arrays","Partitioning & Rearrangement","Microsoft, Amazon, Facebook","High","NGS",""),
("2149","Rearrange Array Elements by Sign","Medium","Arrays","Partitioning & Rearrangement","Amazon","Medium","S",""),
("1899","Merge Triplets to Form Target Triplet","Medium","Arrays","Partitioning & Rearrangement","Google","Low","N",""),

# ============================== STRINGS ==============================
# --- Pattern: String Basics & Manipulation ---
("344","Reverse String","Easy","Strings","String Basics & Manipulation","Amazon, Microsoft","Medium","G",""),
("58","Length of Last Word","Easy","Strings","String Basics & Manipulation","Amazon","Low","",""),
("14","Longest Common Prefix","Easy","Strings","String Basics & Manipulation","Amazon, Google, Adobe","High","G",""),
("13","Roman to Integer","Easy","Strings","String Basics & Manipulation","Amazon, Microsoft, Facebook","High","G",""),
("151","Reverse Words in a String","Medium","Strings","String Basics & Manipulation","Amazon, Microsoft, Google","High","",""),
("8","String to Integer (atoi)","Medium","Strings","String Basics & Manipulation","Amazon, Microsoft, Google","High","",""),
("6","Zigzag Conversion","Medium","Strings","String Basics & Manipulation","Amazon, PayPal","Low","",""),
("43","Multiply Strings","Medium","Strings","String Basics & Manipulation","Facebook, Amazon, Microsoft","Medium","",""),
("68","Text Justification","Hard","Strings","String Basics & Manipulation","Google, Airbnb, LinkedIn","Medium","",""),

# --- Pattern: Anagrams & Character Frequency ---
("242","Valid Anagram","Easy","Strings","Anagrams & Character Frequency","Amazon, Facebook, Google","High","BNGS",""),
("383","Ransom Note","Easy","Strings","Anagrams & Character Frequency","Amazon, Apple","Medium","G",""),
("387","First Unique Character in a String","Easy","Strings","Anagrams & Character Frequency","Amazon, Microsoft, Bloomberg","High","G",""),
("49","Group Anagrams","Medium","Strings","Anagrams & Character Frequency","Amazon, Facebook, Uber","High","BNGS",""),
("1657","Determine if Two Strings Are Close","Medium","Strings","Anagrams & Character Frequency","Amazon","Low","",""),

# --- Pattern: Palindromes ---
("125","Valid Palindrome","Easy","Strings","Palindrome Patterns","Facebook, Amazon, Microsoft","High","BNGS",""),
("9","Palindrome Number","Easy","Strings","Palindrome Patterns","Amazon, Adobe","Medium","",""),
("680","Valid Palindrome II","Easy","Strings","Palindrome Patterns","Facebook, Amazon","High","",""),
("5","Longest Palindromic Substring","Medium","Strings","Palindrome Patterns","Amazon, Microsoft, Google","High","BNGS",""),
("647","Palindromic Substrings","Medium","Strings","Palindrome Patterns","Facebook, Amazon","High","BNG",""),
("131","Palindrome Partitioning","Medium","Strings","Palindrome Patterns","Amazon, Google, Bloomberg","High","NGS",""),
("214","Shortest Palindrome","Hard","Strings","Palindrome Patterns","Google, Amazon","Low","",""),
("132","Palindrome Partitioning II","Hard","Strings","Palindrome Patterns","Google, Amazon","Low","S",""),

# --- Pattern: String Encoding, Parsing & Compression ---
("443","String Compression","Medium","Strings","String Encoding, Parsing & Compression","Amazon, Microsoft, Google","Medium","",""),
("271","Encode and Decode Strings","Medium","Strings","String Encoding, Parsing & Compression","Google, Facebook, Amazon","Medium","BN","P"),
("165","Compare Version Numbers","Medium","Strings","String Encoding, Parsing & Compression","Amazon, Microsoft, Apple","Medium","",""),
("38","Count and Say","Medium","Strings","String Encoding, Parsing & Compression","Facebook, Amazon","Low","",""),

# --- Pattern: String Matching (KMP / Rabin-Karp / Z-Algorithm) ---
("28","Find the Index of the First Occurrence in a String","Easy","Strings","String Matching (KMP / Rabin-Karp)","Amazon, Microsoft, Google","Medium","GS",""),
("459","Repeated Substring Pattern","Easy","Strings","String Matching (KMP / Rabin-Karp)","Google, Amazon","Low","",""),
("686","Repeated String Match","Medium","Strings","String Matching (KMP / Rabin-Karp)","Google, Facebook","Low","",""),
("1392","Longest Happy Prefix","Hard","Strings","String Matching (KMP / Rabin-Karp)","Google","Low","",""),

# ============================== HASHMAP ==============================
# --- Pattern: Hash Lookup & Complement Search ---
("1","Two Sum","Easy","HashMap","Hash Lookup & Complement Search","Amazon, Google, Microsoft, Meta","High","BNGS",""),
("219","Contains Duplicate II","Easy","HashMap","Hash Lookup & Complement Search","Amazon, Google","Medium","",""),
("1512","Number of Good Pairs","Easy","HashMap","Hash Lookup & Complement Search","Amazon","Low","",""),
("454","4Sum II","Medium","HashMap","Hash Lookup & Complement Search","Amazon, Facebook, Google","Medium","",""),
("1099","Two Sum Less Than K","Easy","HashMap","Hash Lookup & Complement Search","Amazon, Facebook","Low","","P"),
("149","Max Points on a Line","Hard","HashMap","Hash Lookup & Complement Search","Google, Apple, LinkedIn","Medium","",""),

# --- Pattern: Frequency Map & Counting ---
("1207","Unique Number of Occurrences","Easy","HashMap","Frequency Map & Counting","Amazon","Low","",""),
("2215","Find the Difference of Two Arrays","Easy","HashMap","Frequency Map & Counting","Amazon","Low","",""),
("451","Sort Characters By Frequency","Medium","HashMap","Frequency Map & Counting","Amazon, Google, Bloomberg","Medium","",""),
("1636","Sort Array by Increasing Frequency","Easy","HashMap","Frequency Map & Counting","Amazon","Low","",""),
("2405","Optimal Partition of String","Medium","HashMap","Frequency Map & Counting","Amazon, Google","Low","",""),
("895","Maximum Frequency Stack","Hard","HashMap","Frequency Map & Counting","Amazon, Facebook, Google","Medium","",""),

# --- Pattern: Mapping / Bijection & Grouping ---
("205","Isomorphic Strings","Easy","HashMap","Mapping, Bijection & Grouping","Google, Amazon, LinkedIn","Medium","G",""),
("290","Word Pattern","Easy","HashMap","Mapping, Bijection & Grouping","Google, Amazon, Dropbox","Medium","",""),
("890","Find and Replace Pattern","Medium","HashMap","Mapping, Bijection & Grouping","Amazon, Google","Low","",""),
("249","Group Shifted Strings","Medium","HashMap","Mapping, Bijection & Grouping","Google, Facebook, Uber","Medium","","P"),
("299","Bulls and Cows","Medium","HashMap","Mapping, Bijection & Grouping","Google, Amazon","Low","",""),

# ============================== HASHSET ==============================
# --- Pattern: Uniqueness & Membership Testing ---
("217","Contains Duplicate","Easy","HashSet","Uniqueness & Membership Testing","Amazon, Apple, Microsoft","High","BNGS",""),
("349","Intersection of Two Arrays","Easy","HashSet","Uniqueness & Membership Testing","Amazon, Facebook","Medium","",""),
("350","Intersection of Two Arrays II","Easy","HashSet","Uniqueness & Membership Testing","Amazon, Facebook, LinkedIn","Medium","",""),
("202","Happy Number","Easy","HashSet","Uniqueness & Membership Testing","Amazon, Google, Uber","Medium","G",""),
("36","Valid Sudoku","Medium","HashSet","Uniqueness & Membership Testing","Amazon, Apple, Uber","High","NG",""),
("128","Longest Consecutive Sequence","Medium","HashSet","Uniqueness & Membership Testing","Google, Amazon, Facebook","High","BNGS",""),
("2013","Detect Squares","Medium","HashSet","Uniqueness & Membership Testing","Google, Amazon","Low","",""),

# ============================== SORTING ==============================
# --- Pattern: Custom Comparator Sorting ---
("1051","Height Checker","Easy","Sorting","Custom Comparator Sorting","Amazon","Low","",""),
("953","Verifying an Alien Dictionary","Easy","Sorting","Custom Comparator Sorting","Facebook, Amazon, Google","High","",""),
("179","Largest Number","Medium","Sorting","Custom Comparator Sorting","Amazon, Microsoft, Google","Medium","",""),
("937","Reorder Data in Log Files","Medium","Sorting","Custom Comparator Sorting","Amazon","High","",""),
("406","Queue Reconstruction by Height","Medium","Sorting","Custom Comparator Sorting","Amazon, Google, Facebook","Medium","",""),

# --- Pattern: Counting Sort & Bucket Sort ---
("1122","Relative Sort Array","Easy","Sorting","Counting Sort & Bucket Sort","Amazon","Low","",""),
("274","H-Index","Medium","Sorting","Counting Sort & Bucket Sort","Google, Facebook, Amazon","Medium","",""),
("1471","The k Strongest Values in an Array","Medium","Sorting","Counting Sort & Bucket Sort","Amazon","Low","",""),
("164","Maximum Gap","Hard","Sorting","Counting Sort & Bucket Sort","Google, Amazon","Low","",""),

# --- Pattern: Merge Sort & Inversion Counting ---
("912","Sort an Array","Medium","Sorting","Merge Sort & Inversion Counting","Amazon, Microsoft, Google","High","S",""),
("2179","Count Good Triplets in an Array","Hard","Sorting","Merge Sort & Inversion Counting","Google, Amazon","Low","",""),
("315","Count of Smaller Numbers After Self","Hard","Sorting","Merge Sort & Inversion Counting","Google, Amazon, Uber","Medium","",""),
("493","Reverse Pairs","Hard","Sorting","Merge Sort & Inversion Counting","Google, Amazon","Medium","S",""),

# --- Pattern: Quickselect / Kth Element ---
("324","Wiggle Sort II","Medium","Sorting","Quickselect / Kth Element","Google, Facebook","Low","",""),
("215","Kth Largest Element in an Array","Medium","Sorting","Quickselect / Kth Element","Amazon, Facebook, Google, Microsoft","High","BNGS",""),
("973","K Closest Points to Origin","Medium","Sorting","Quickselect / Kth Element","Amazon, Facebook, Google, Uber","High","NG",""),

# ============================== BINARY SEARCH ==============================
# --- Pattern: Classic Binary Search on Sorted Array ---
("704","Binary Search","Easy","Binary Search","Classic Binary Search on Sorted Array","Amazon, Google, Microsoft","High","NGS",""),
("35","Search Insert Position","Easy","Binary Search","Classic Binary Search on Sorted Array","Amazon, Microsoft","High","GS",""),
("744","Find Smallest Letter Greater Than Target","Easy","Binary Search","Classic Binary Search on Sorted Array","Amazon, LinkedIn","Low","",""),
("278","First Bad Version","Easy","Binary Search","Classic Binary Search on Sorted Array","Facebook, Google, Amazon","High","G",""),
("34","Find First and Last Position of Element in Sorted Array","Medium","Binary Search","Classic Binary Search on Sorted Array","Amazon, Facebook, LinkedIn","High","GS",""),
("540","Single Element in a Sorted Array","Medium","Binary Search","Classic Binary Search on Sorted Array","Amazon, Microsoft, Google","Medium","S",""),
("658","Find K Closest Elements","Medium","Binary Search","Classic Binary Search on Sorted Array","Amazon, Google, Facebook","Medium","",""),
("4","Median of Two Sorted Arrays","Hard","Binary Search","Classic Binary Search on Sorted Array","Amazon, Google, Microsoft, Adobe","High","BNGS",""),

# --- Pattern: Rotated & Mountain Arrays ---
("852","Peak Index in a Mountain Array","Medium","Binary Search","Rotated & Mountain Arrays","Amazon, Google","Medium","",""),
("162","Find Peak Element","Medium","Binary Search","Rotated & Mountain Arrays","Google, Facebook, Amazon","High","NS",""),
("153","Find Minimum in Rotated Sorted Array","Medium","Binary Search","Rotated & Mountain Arrays","Amazon, Microsoft, Google","High","BNGS",""),
("33","Search in Rotated Sorted Array","Medium","Binary Search","Rotated & Mountain Arrays","Amazon, Facebook, Microsoft","High","BNGS",""),
("81","Search in Rotated Sorted Array II","Medium","Binary Search","Rotated & Mountain Arrays","Amazon, Facebook","Medium","S",""),
("154","Find Minimum in Rotated Sorted Array II","Hard","Binary Search","Rotated & Mountain Arrays","Amazon, Google","Medium","S",""),
("1901","Find a Peak Element II","Medium","Binary Search","Rotated & Mountain Arrays","Google, Amazon","Low","",""),

# --- Pattern: Binary Search on Answer (Search Space) ---
("1855","Maximum Distance Between a Pair of Values","Medium","Binary Search","Binary Search on Answer (Search Space)","Amazon","Low","",""),
("875","Koko Eating Bananas","Medium","Binary Search","Binary Search on Answer (Search Space)","Amazon, Google, Facebook","High","NGS",""),
("1011","Capacity To Ship Packages Within D Days","Medium","Binary Search","Binary Search on Answer (Search Space)","Amazon, Google, Microsoft","High","S",""),
("1482","Minimum Number of Days to Make m Bouquets","Medium","Binary Search","Binary Search on Answer (Search Space)","Google, Amazon","Medium","S",""),
("1760","Minimum Limit of Balls in a Bag","Medium","Binary Search","Binary Search on Answer (Search Space)","Amazon, Google","Low","",""),
("410","Split Array Largest Sum","Hard","Binary Search","Binary Search on Answer (Search Space)","Google, Amazon, Facebook","Medium","S",""),
("1231","Divide Chocolate","Hard","Binary Search","Binary Search on Answer (Search Space)","Google","Low","","P"),
("1552","Magnetic Force Between Two Balls (Aggressive Cows)","Medium","Binary Search","Binary Search on Answer (Search Space)","Amazon, Google","Medium","S",""),

# --- Pattern: Binary Search on 2D Matrix ---
("74","Search a 2D Matrix","Medium","Binary Search","Binary Search on 2D Matrix","Amazon, Microsoft, Google","High","NGS",""),
("240","Search a 2D Matrix II","Medium","Binary Search","Binary Search on 2D Matrix","Amazon, Google, Facebook","High","GS",""),
("378","Kth Smallest Element in a Sorted Matrix","Medium","Binary Search","Binary Search on 2D Matrix","Amazon, Google, Uber","Medium","",""),
("668","Kth Smallest Number in Multiplication Table","Hard","Binary Search","Binary Search on 2D Matrix","Google","Low","",""),

# ============================== SLIDING WINDOW ==============================
# --- Pattern: Fixed Size Window ---
("643","Maximum Average Subarray I","Easy","Sliding Window","Fixed Size Window","Amazon, Google","Medium","",""),
("1456","Maximum Number of Vowels in a Substring of Given Length","Medium","Sliding Window","Fixed Size Window","Amazon","Low","",""),
("567","Permutation in String","Medium","Sliding Window","Fixed Size Window","Facebook, Amazon, Microsoft","High","NG",""),
("438","Find All Anagrams in a String","Medium","Sliding Window","Fixed Size Window","Amazon, Facebook, Google","High","GS",""),
("1423","Maximum Points You Can Obtain from Cards","Medium","Sliding Window","Fixed Size Window","Amazon, Google","Medium","S",""),
("2461","Maximum Sum of Distinct Subarrays With Length K","Medium","Sliding Window","Fixed Size Window","Amazon","Low","",""),

# --- Pattern: Variable Size Window (Longest) ---
("3","Longest Substring Without Repeating Characters","Medium","Sliding Window","Variable Window (Longest)","Amazon, Google, Facebook, Bloomberg","High","BNGS",""),
("424","Longest Repeating Character Replacement","Medium","Sliding Window","Variable Window (Longest)","Google, Amazon","High","BNGS",""),
("1004","Max Consecutive Ones III","Medium","Sliding Window","Variable Window (Longest)","Amazon, Google, Facebook","High","S",""),
("904","Fruit Into Baskets","Medium","Sliding Window","Variable Window (Longest)","Google, Amazon","Medium","S",""),
("340","Longest Substring with At Most K Distinct Characters","Medium","Sliding Window","Variable Window (Longest)","Google, Amazon, Facebook","High","S","P"),
("1493","Longest Subarray of 1's After Deleting One Element","Medium","Sliding Window","Variable Window (Longest)","Amazon, Google","Medium","",""),
("159","Longest Substring with At Most Two Distinct Characters","Medium","Sliding Window","Variable Window (Longest)","Google, Amazon","Medium","","P"),

# --- Pattern: Variable Size Window (Shortest / Minimum) ---
("209","Minimum Size Subarray Sum","Medium","Sliding Window","Variable Window (Shortest / Minimum)","Amazon, Google, Facebook","High","GS",""),
("1234","Replace the Substring for Balanced String","Medium","Sliding Window","Variable Window (Shortest / Minimum)","Google","Low","",""),
("76","Minimum Window Substring","Hard","Sliding Window","Variable Window (Shortest / Minimum)","Facebook, Amazon, Uber, LinkedIn","High","BNGS",""),
("727","Minimum Window Subsequence","Hard","Sliding Window","Variable Window (Shortest / Minimum)","Google, Facebook","Medium","","P"),

# --- Pattern: Counting Subarrays with Window ---
("713","Subarray Product Less Than K","Medium","Sliding Window","Counting Subarrays with Window","Amazon, Google","Medium","",""),
("930","Binary Subarrays With Sum","Medium","Sliding Window","Counting Subarrays with Window","Amazon, Google","Medium","",""),
("1248","Count Number of Nice Subarrays","Medium","Sliding Window","Counting Subarrays with Window","Amazon, Google","Medium","",""),
("992","Subarrays with K Different Integers","Hard","Sliding Window","Counting Subarrays with Window","Google, Amazon","Medium","",""),

# ============================== TWO POINTERS ==============================
# --- Pattern: Opposite-Direction Two Pointers ---
("977","Squares of a Sorted Array","Easy","Two Pointers","Opposite-Direction Two Pointers","Amazon, Facebook","High","G",""),
("167","Two Sum II - Input Array Is Sorted","Medium","Two Pointers","Opposite-Direction Two Pointers","Amazon, Facebook, Google","High","NGS",""),
("11","Container With Most Water","Medium","Two Pointers","Opposite-Direction Two Pointers","Amazon, Facebook, Google, Adobe","High","BNGS",""),
("15","3Sum","Medium","Two Pointers","Opposite-Direction Two Pointers","Amazon, Facebook, Microsoft, Adobe","High","BNGS",""),
("16","3Sum Closest","Medium","Two Pointers","Opposite-Direction Two Pointers","Amazon, Facebook, Google","High","S",""),
("18","4Sum","Medium","Two Pointers","Opposite-Direction Two Pointers","Amazon, Google, Adobe","Medium","S",""),
("42","Trapping Rain Water","Hard","Two Pointers","Opposite-Direction Two Pointers","Amazon, Google, Goldman Sachs","High","BNGS",""),

# --- Pattern: Same-Direction (Fast/Slow Read-Write) Pointers ---
("392","Is Subsequence","Easy","Two Pointers","Same-Direction Read-Write Pointers","Google, Amazon, Pinterest","Medium","G",""),
("80","Remove Duplicates from Sorted Array II","Medium","Two Pointers","Same-Direction Read-Write Pointers","Amazon, Facebook","Medium","",""),
("845","Longest Mountain in Array","Medium","Two Pointers","Same-Direction Read-Write Pointers","Amazon, Google","Medium","",""),
("1888","Minimum Number of Flips to Make Binary String Alternating","Medium","Two Pointers","Same-Direction Read-Write Pointers","Google","Low","",""),

# --- Pattern: Merging Two Sequences ---
("2540","Minimum Common Value","Easy","Two Pointers","Merging Two Sequences","Amazon","Low","",""),
("986","Interval List Intersections","Medium","Two Pointers","Merging Two Sequences","Facebook, Amazon, Google","High","",""),
("1229","Meeting Scheduler","Medium","Two Pointers","Merging Two Sequences","Google, Amazon","Medium","","P"),
("826","Most Profit Assigning Work","Medium","Two Pointers","Merging Two Sequences","Amazon, Google","Low","",""),

# ============================== FAST & SLOW POINTERS ==============================
# --- Pattern: Cycle Detection (Floyd's Tortoise & Hare) ---
("141","Linked List Cycle","Easy","Fast Slow Pointers","Cycle Detection (Floyd's Algorithm)","Amazon, Microsoft, Bloomberg","High","BNGS",""),
("142","Linked List Cycle II","Medium","Fast Slow Pointers","Cycle Detection (Floyd's Algorithm)","Amazon, Microsoft, Google","High","GS",""),
("287","Find the Duplicate Number","Medium","Fast Slow Pointers","Cycle Detection (Floyd's Algorithm)","Amazon, Google, Microsoft","High","NGS",""),
("457","Circular Array Loop","Medium","Fast Slow Pointers","Cycle Detection (Floyd's Algorithm)","Amazon, Google","Low","",""),

# --- Pattern: Finding Middle / Nth Node ---
("876","Middle of the Linked List","Easy","Fast Slow Pointers","Finding Middle / Nth Node","Amazon, Facebook","High","GS",""),
("234","Palindrome Linked List","Easy","Fast Slow Pointers","Finding Middle / Nth Node","Amazon, Facebook, Microsoft","High","GS",""),
("19","Remove Nth Node From End of List","Medium","Fast Slow Pointers","Finding Middle / Nth Node","Amazon, Facebook, Microsoft","High","BNGS",""),
("143","Reorder List","Medium","Fast Slow Pointers","Finding Middle / Nth Node","Amazon, Facebook, Microsoft","High","BNGS",""),

# ============================== PREFIX SUM ==============================
# --- Pattern: 1D Prefix Sum & Range Queries ---
("724","Find Pivot Index","Easy","Prefix Sum","1D Prefix Sum & Range Queries","Amazon, Google","Medium","G",""),
("303","Range Sum Query - Immutable","Easy","Prefix Sum","1D Prefix Sum & Range Queries","Facebook, Amazon","Medium","",""),
("1732","Find the Highest Altitude","Easy","Prefix Sum","1D Prefix Sum & Range Queries","Amazon","Low","",""),
("238","Product of Array Except Self","Medium","Prefix Sum","1D Prefix Sum & Range Queries","Amazon, Facebook, Microsoft, Apple","High","BNGS",""),
("2574","Left and Right Sum Differences","Easy","Prefix Sum","1D Prefix Sum & Range Queries","Amazon","Low","",""),

# --- Pattern: Prefix Sum + HashMap (Subarray Counting) ---
("560","Subarray Sum Equals K","Medium","Prefix Sum","Prefix Sum + HashMap (Subarray Counting)","Facebook, Amazon, Google","High","NGS",""),
("525","Contiguous Array","Medium","Prefix Sum","Prefix Sum + HashMap (Subarray Counting)","Facebook, Amazon","High","",""),
("523","Continuous Subarray Sum","Medium","Prefix Sum","Prefix Sum + HashMap (Subarray Counting)","Facebook, Amazon, Google","High","",""),
("974","Subarray Sums Divisible by K","Medium","Prefix Sum","Prefix Sum + HashMap (Subarray Counting)","Amazon, Google","Medium","",""),
("325","Maximum Size Subarray Sum Equals k","Medium","Prefix Sum","Prefix Sum + HashMap (Subarray Counting)","Facebook, Amazon","Medium","","P"),
("862","Shortest Subarray with Sum at Least K","Hard","Prefix Sum","Prefix Sum + HashMap (Subarray Counting)","Google, Amazon","Medium","",""),

# --- Pattern: 2D Prefix Sum ---
("304","Range Sum Query 2D - Immutable","Medium","Prefix Sum","2D Prefix Sum","Amazon, Facebook","Medium","",""),
("1314","Matrix Block Sum","Medium","Prefix Sum","2D Prefix Sum","Amazon, Google","Low","",""),
("363","Max Sum of Rectangle No Larger Than K","Hard","Prefix Sum","2D Prefix Sum","Google, Amazon","Medium","",""),

# --- Pattern: Difference Array (Range Update) ---
("1094","Car Pooling","Medium","Prefix Sum","Difference Array (Range Update)","Amazon, Google, Uber","Medium","",""),
("1109","Corporate Flight Bookings","Medium","Prefix Sum","Difference Array (Range Update)","Amazon, Google","Medium","",""),
("370","Range Addition","Medium","Prefix Sum","Difference Array (Range Update)","Google, Amazon","Medium","","P"),
("2381","Shifting Letters II","Medium","Prefix Sum","Difference Array (Range Update)","Amazon, Google","Low","",""),

# ============================== INTERVALS ==============================
# --- Pattern: Merging & Inserting Intervals ---
("252","Meeting Rooms","Easy","Intervals","Merging & Inserting Intervals","Facebook, Amazon, Google","High","BN","P"),
("56","Merge Intervals","Medium","Intervals","Merging & Inserting Intervals","Amazon, Facebook, Google, Microsoft","High","BNGS",""),
("57","Insert Interval","Medium","Intervals","Merging & Inserting Intervals","Google, Amazon, Facebook","High","BNGS",""),
("1288","Remove Covered Intervals","Medium","Intervals","Merging & Inserting Intervals","Amazon, Google","Low","",""),
("759","Employee Free Time","Hard","Intervals","Merging & Inserting Intervals","Google, Facebook, Amazon","Medium","BN","P"),

# --- Pattern: Greedy Interval Scheduling ---
("435","Non-overlapping Intervals","Medium","Intervals","Greedy Interval Scheduling","Amazon, Google, Facebook","High","BNGS",""),
("452","Minimum Number of Arrows to Burst Balloons","Medium","Intervals","Greedy Interval Scheduling","Amazon, Google, Facebook","Medium","",""),
("763","Partition Labels","Medium","Intervals","Greedy Interval Scheduling","Amazon, Facebook, Google","High","G",""),
("1235","Maximum Profit in Job Scheduling","Hard","Intervals","Greedy Interval Scheduling","Google, Amazon, LinkedIn","High","",""),

# --- Pattern: Sweep Line / Resource Allocation ---
("253","Meeting Rooms II","Medium","Intervals","Sweep Line / Resource Allocation","Google, Amazon, Facebook, Uber","High","BNGS","P"),
("1854","Maximum Population Year","Easy","Intervals","Sweep Line / Resource Allocation","Amazon","Low","",""),
("729","My Calendar I","Medium","Intervals","Sweep Line / Resource Allocation","Google, Amazon","Medium","",""),
("731","My Calendar II","Medium","Intervals","Sweep Line / Resource Allocation","Google, Amazon","Medium","",""),
("1851","Minimum Interval to Include Each Query","Hard","Intervals","Sweep Line / Resource Allocation","Google, Amazon","Low","N",""),
("218","The Skyline Problem","Hard","Intervals","Sweep Line / Resource Allocation","Google, Amazon, Facebook","Medium","",""),
]
