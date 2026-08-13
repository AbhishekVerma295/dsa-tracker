# -*- coding: utf-8 -*-
"""
DSA Tracker question bank - PART 2
Topics: Stack, Queue, Monotonic Stack, Deque, Linked List, Trees, BST,
        Heap, Trie, Bit Manipulation, Recursion, Backtracking, Greedy
"""

PART2 = [
# ============================== STACK ==============================
# --- Pattern: Parentheses & Bracket Matching ---
("20","Valid Parentheses","Easy","Stack","Parentheses & Bracket Matching","Amazon, Google, Facebook, Microsoft","High","BNGS",""),
("1614","Maximum Nesting Depth of the Parentheses","Easy","Stack","Parentheses & Bracket Matching","Amazon","Low","",""),
("921","Minimum Add to Make Parentheses Valid","Medium","Stack","Parentheses & Bracket Matching","Facebook, Amazon, Google","High","",""),
("1249","Minimum Remove to Make Valid Parentheses","Medium","Stack","Parentheses & Bracket Matching","Facebook, Amazon, Google","High","",""),
("678","Valid Parenthesis String","Medium","Stack","Parentheses & Bracket Matching","Facebook, Amazon, Google","High","N",""),
("32","Longest Valid Parentheses","Hard","Stack","Parentheses & Bracket Matching","Amazon, Google, Facebook","Medium","S",""),

# --- Pattern: Stack Simulation ---
("682","Baseball Game","Easy","Stack","Stack Simulation","Amazon","Low","",""),
("1047","Remove All Adjacent Duplicates In String","Easy","Stack","Stack Simulation","Amazon, Google, Facebook","Medium","",""),
("155","Min Stack","Medium","Stack","Stack Simulation","Amazon, Google, Bloomberg","High","BNGS",""),
("150","Evaluate Reverse Polish Notation","Medium","Stack","Stack Simulation","Amazon, LinkedIn, Facebook","High","NGS",""),
("71","Simplify Path","Medium","Stack","Stack Simulation","Facebook, Amazon, Microsoft","High","",""),
("735","Asteroid Collision","Medium","Stack","Stack Simulation","Amazon, Google, Uber","High","",""),
("946","Validate Stack Sequences","Medium","Stack","Stack Simulation","Amazon, Google","Medium","",""),
("853","Car Fleet","Medium","Stack","Stack Simulation","Amazon, Google","Medium","N",""),

# --- Pattern: Expression Evaluation & Parsing ---
("394","Decode String","Medium","Stack","Expression Evaluation & Parsing","Google, Amazon, Facebook","High","N",""),
("227","Basic Calculator II","Medium","Stack","Expression Evaluation & Parsing","Amazon, Facebook, Google","High","",""),
("224","Basic Calculator","Hard","Stack","Expression Evaluation & Parsing","Google, Amazon, Facebook","High","",""),
("772","Basic Calculator III","Hard","Stack","Expression Evaluation & Parsing","Google, Facebook","Medium","","P"),

# --- Pattern: Stack-Based Iterators ---
("341","Flatten Nested List Iterator","Medium","Stack","Stack-Based Iterators","Facebook, Google, Amazon","Medium","",""),
("173","Binary Search Tree Iterator","Medium","Stack","Stack-Based Iterators","Facebook, Amazon, Microsoft","High","N",""),
("1586","Binary Search Tree Iterator II","Medium","Stack","Stack-Based Iterators","Facebook","Low","","P"),

# ============================== QUEUE ==============================
# --- Pattern: Queue Design & Simulation ---
("933","Number of Recent Calls","Easy","Queue","Queue Design & Simulation","Amazon, Google","Low","",""),
("225","Implement Stack using Queues","Easy","Queue","Queue Design & Simulation","Amazon, Microsoft, Bloomberg","Medium","",""),
("232","Implement Queue using Stacks","Easy","Queue","Queue Design & Simulation","Amazon, Microsoft, Bloomberg","High","NG",""),
("622","Design Circular Queue","Medium","Queue","Queue Design & Simulation","Amazon, Google","Medium","",""),
("1352","Product of the Last K Numbers","Medium","Queue","Queue Design & Simulation","Amazon","Low","",""),

# --- Pattern: BFS Queue Processing ---
("346","Moving Average from Data Stream","Easy","Queue","BFS Queue Processing","Amazon, Google, Facebook","Medium","","P"),
("362","Design Hit Counter","Medium","Queue","BFS Queue Processing","Google, Amazon, Dropbox","Medium","","P"),
("281","Zigzag Iterator","Medium","Queue","BFS Queue Processing","Google, Facebook","Low","","P"),

# ============================== MONOTONIC STACK ==============================
# --- Pattern: Next Greater / Smaller Element ---
("496","Next Greater Element I","Easy","Monotonic Stack","Next Greater / Smaller Element","Amazon, Google, Bloomberg","Medium","",""),
("1475","Final Prices With a Special Discount in a Shop","Easy","Monotonic Stack","Next Greater / Smaller Element","Amazon","Low","",""),
("503","Next Greater Element II","Medium","Monotonic Stack","Next Greater / Smaller Element","Amazon, Google, Facebook","High","S",""),
("739","Daily Temperatures","Medium","Monotonic Stack","Next Greater / Smaller Element","Amazon, Facebook, Google","High","NGS",""),
("901","Online Stock Span","Medium","Monotonic Stack","Next Greater / Smaller Element","Amazon, Google, Bloomberg","High","",""),
("456","132 Pattern","Medium","Monotonic Stack","Next Greater / Smaller Element","Amazon, Google","Medium","N",""),

# --- Pattern: Histogram & Rectangle Problems ---
("907","Sum of Subarray Minimums","Medium","Monotonic Stack","Histogram & Rectangle Problems","Amazon, Google","Medium","",""),
("84","Largest Rectangle in Histogram","Hard","Monotonic Stack","Histogram & Rectangle Problems","Amazon, Google, Facebook","High","NGS",""),
("85","Maximal Rectangle","Hard","Monotonic Stack","Histogram & Rectangle Problems","Amazon, Google, Facebook","Medium","S",""),
("1130","Minimum Cost Tree From Leaf Values","Medium","Monotonic Stack","Histogram & Rectangle Problems","Google, Amazon","Low","",""),

# --- Pattern: Lexicographically Smallest Sequence ---
("402","Remove K Digits","Medium","Monotonic Stack","Lexicographically Smallest Sequence","Google, Amazon, Facebook","High","",""),
("316","Remove Duplicate Letters","Medium","Monotonic Stack","Lexicographically Smallest Sequence","Google, Amazon","Medium","",""),
("1673","Find the Most Competitive Subsequence","Medium","Monotonic Stack","Lexicographically Smallest Sequence","Amazon, Google","Low","",""),

# ============================== DEQUE ==============================
# --- Pattern: Monotonic Deque (Sliding Window Extremes) ---
("239","Sliding Window Maximum","Hard","Deque","Monotonic Deque (Window Extremes)","Amazon, Google, Facebook, Uber","High","BNGS",""),
("1438","Longest Continuous Subarray With Absolute Diff <= Limit","Medium","Deque","Monotonic Deque (Window Extremes)","Amazon, Google","Medium","",""),
("1696","Jump Game VI","Medium","Deque","Monotonic Deque (Window Extremes)","Amazon, Google","Medium","",""),
("1499","Max Value of Equation","Hard","Deque","Monotonic Deque (Window Extremes)","Google, Amazon","Low","",""),

# --- Pattern: Deque as Double-Ended Structure ---
("641","Design Circular Deque","Medium","Deque","Deque as Double-Ended Structure","Amazon, Google","Low","",""),
("1670","Design Front Middle Back Queue","Medium","Deque","Deque as Double-Ended Structure","Amazon","Low","",""),
("1425","Constrained Subsequence Sum","Hard","Deque","Deque as Double-Ended Structure","Google, Amazon","Low","",""),

# ============================== LINKED LIST ==============================
# --- Pattern: Traversal, Reversal & Deletion ---
("206","Reverse Linked List","Easy","Linked List","Traversal, Reversal & Deletion","Amazon, Microsoft, Google, Meta","High","BNGS",""),
("21","Merge Two Sorted Lists","Easy","Linked List","Traversal, Reversal & Deletion","Amazon, Microsoft, Apple","High","BNGS",""),
("83","Remove Duplicates from Sorted List","Easy","Linked List","Traversal, Reversal & Deletion","Amazon, Microsoft","Medium","",""),
("203","Remove Linked List Elements","Easy","Linked List","Traversal, Reversal & Deletion","Amazon, Google","Medium","",""),
("160","Intersection of Two Linked Lists","Easy","Linked List","Traversal, Reversal & Deletion","Amazon, Microsoft, Bloomberg","High","GS",""),
("92","Reverse Linked List II","Medium","Linked List","Traversal, Reversal & Deletion","Amazon, Microsoft, Facebook","High","",""),
("24","Swap Nodes in Pairs","Medium","Linked List","Traversal, Reversal & Deletion","Amazon, Microsoft, Bloomberg","Medium","",""),
("82","Remove Duplicates from Sorted List II","Medium","Linked List","Traversal, Reversal & Deletion","Amazon, Microsoft","Medium","",""),
("25","Reverse Nodes in k-Group","Hard","Linked List","Traversal, Reversal & Deletion","Amazon, Facebook, Microsoft, Google","High","NS",""),

# --- Pattern: Rearrangement & Partitioning ---
("61","Rotate List","Medium","Linked List","Rearrangement & Partitioning","Amazon, Microsoft, LinkedIn","Medium","",""),
("86","Partition List","Medium","Linked List","Rearrangement & Partitioning","Amazon, Microsoft","Medium","",""),
("328","Odd Even Linked List","Medium","Linked List","Rearrangement & Partitioning","Amazon, Microsoft, Bloomberg","Medium","",""),
("148","Sort List (Merge Sort on List)","Medium","Linked List","Rearrangement & Partitioning","Amazon, Microsoft, Google","High","N",""),

# --- Pattern: Arithmetic on Linked Lists ---
("2","Add Two Numbers","Medium","Linked List","Arithmetic on Linked Lists","Amazon, Microsoft, Bloomberg, Adobe","High","NGS",""),
("445","Add Two Numbers II","Medium","Linked List","Arithmetic on Linked Lists","Amazon, Microsoft, Facebook","Medium","",""),
("369","Plus One Linked List","Medium","Linked List","Arithmetic on Linked Lists","Google, Amazon","Low","","P"),

# --- Pattern: Advanced Pointer Manipulation ---
("138","Copy List with Random Pointer","Medium","Linked List","Advanced Pointer Manipulation","Amazon, Facebook, Microsoft","High","NGS",""),
("430","Flatten a Multilevel Doubly Linked List","Medium","Linked List","Advanced Pointer Manipulation","Amazon, Facebook, Google","Medium","",""),
("1171","Remove Zero Sum Consecutive Nodes from Linked List","Medium","Linked List","Advanced Pointer Manipulation","Amazon, Google","Low","",""),
("2181","Merge Nodes in Between Zeros","Medium","Linked List","Advanced Pointer Manipulation","Amazon","Low","",""),

# ============================== TREES ==============================
# --- Pattern: DFS Traversals (Pre/In/Post) ---
("144","Binary Tree Preorder Traversal","Easy","Trees","DFS Traversals (Pre / In / Post)","Amazon, Microsoft","Medium","S",""),
("94","Binary Tree Inorder Traversal","Easy","Trees","DFS Traversals (Pre / In / Post)","Amazon, Microsoft, Facebook","High","GS",""),
("145","Binary Tree Postorder Traversal","Easy","Trees","DFS Traversals (Pre / In / Post)","Amazon, Microsoft","Medium","S",""),
("104","Maximum Depth of Binary Tree","Easy","Trees","DFS Traversals (Pre / In / Post)","Amazon, Google, LinkedIn","High","BNGS",""),
("111","Minimum Depth of Binary Tree","Easy","Trees","DFS Traversals (Pre / In / Post)","Amazon, Facebook","Medium","",""),
("226","Invert Binary Tree","Easy","Trees","DFS Traversals (Pre / In / Post)","Google, Amazon, Facebook","High","BNGS",""),
("100","Same Tree","Easy","Trees","DFS Traversals (Pre / In / Post)","Amazon, Google, Facebook","High","BNGS",""),
("101","Symmetric Tree","Easy","Trees","DFS Traversals (Pre / In / Post)","Amazon, Microsoft, LinkedIn","High","GS",""),
("572","Subtree of Another Tree","Easy","Trees","DFS Traversals (Pre / In / Post)","Amazon, Facebook, Google","High","BNGS",""),
("617","Merge Two Binary Trees","Easy","Trees","DFS Traversals (Pre / In / Post)","Amazon, Adobe","Medium","",""),

# --- Pattern: BFS / Level Order Traversal ---
("637","Average of Levels in Binary Tree","Easy","Trees","BFS / Level Order Traversal","Facebook, Amazon","Medium","",""),
("107","Binary Tree Level Order Traversal II","Medium","Trees","BFS / Level Order Traversal","Amazon, Microsoft","Medium","",""),
("102","Binary Tree Level Order Traversal","Medium","Trees","BFS / Level Order Traversal","Amazon, Microsoft, Facebook, LinkedIn","High","BNGS",""),
("103","Binary Tree Zigzag Level Order Traversal","Medium","Trees","BFS / Level Order Traversal","Amazon, Microsoft, Facebook","High","S",""),
("199","Binary Tree Right Side View","Medium","Trees","BFS / Level Order Traversal","Facebook, Amazon, Microsoft","High","NGS",""),
("116","Populating Next Right Pointers in Each Node","Medium","Trees","BFS / Level Order Traversal","Amazon, Microsoft, Facebook","Medium","",""),
("662","Maximum Width of Binary Tree","Medium","Trees","BFS / Level Order Traversal","Amazon, Microsoft, Google","Medium","",""),
("314","Binary Tree Vertical Order Traversal","Medium","Trees","BFS / Level Order Traversal","Facebook, Amazon, Microsoft","High","","P"),
("987","Vertical Order Traversal of a Binary Tree","Hard","Trees","BFS / Level Order Traversal","Amazon, Facebook, Google","High","S",""),

# --- Pattern: Tree Properties & Path Sums ---
("110","Balanced Binary Tree","Easy","Trees","Tree Properties & Path Sums","Amazon, Google, Facebook","High","NGS",""),
("543","Diameter of Binary Tree","Easy","Trees","Tree Properties & Path Sums","Facebook, Amazon, Google","High","NGS",""),
("112","Path Sum","Easy","Trees","Tree Properties & Path Sums","Amazon, Microsoft","Medium","S",""),
("257","Binary Tree Paths","Easy","Trees","Tree Properties & Path Sums","Amazon, Google, Facebook","Medium","",""),
("113","Path Sum II","Medium","Trees","Tree Properties & Path Sums","Amazon, Facebook, Microsoft","Medium","S",""),
("129","Sum Root to Leaf Numbers","Medium","Trees","Tree Properties & Path Sums","Amazon, Facebook","Medium","",""),
("437","Path Sum III","Medium","Trees","Tree Properties & Path Sums","Amazon, Facebook, Google","High","",""),
("1448","Count Good Nodes in Binary Tree","Medium","Trees","Tree Properties & Path Sums","Amazon, Microsoft","Medium","N",""),
("124","Binary Tree Maximum Path Sum","Hard","Trees","Tree Properties & Path Sums","Amazon, Facebook, Google, Microsoft","High","BNGS",""),

# --- Pattern: Lowest Common Ancestor & Distance ---
("236","Lowest Common Ancestor of a Binary Tree","Medium","Trees","Lowest Common Ancestor & Distance","Facebook, Amazon, Microsoft, LinkedIn","High","NGS",""),
("1123","Lowest Common Ancestor of Deepest Leaves","Medium","Trees","Lowest Common Ancestor & Distance","Amazon, Google","Low","",""),
("863","All Nodes Distance K in Binary Tree","Medium","Trees","Lowest Common Ancestor & Distance","Amazon, Facebook, Google","High","S",""),
("1650","Lowest Common Ancestor of a Binary Tree III","Medium","Trees","Lowest Common Ancestor & Distance","Facebook, Amazon","High","","P"),
("2385","Amount of Time for Binary Tree to Be Infected","Medium","Trees","Lowest Common Ancestor & Distance","Amazon, Google","Medium","",""),

# --- Pattern: Tree Construction & Serialization ---
("105","Construct Binary Tree from Preorder and Inorder Traversal","Medium","Trees","Tree Construction & Serialization","Amazon, Microsoft, Facebook","High","BNGS",""),
("106","Construct Binary Tree from Inorder and Postorder Traversal","Medium","Trees","Tree Construction & Serialization","Amazon, Microsoft","Medium","S",""),
("889","Construct Binary Tree from Preorder and Postorder Traversal","Medium","Trees","Tree Construction & Serialization","Amazon, Google","Low","",""),
("114","Flatten Binary Tree to Linked List","Medium","Trees","Tree Construction & Serialization","Amazon, Microsoft, Facebook","High","S",""),
("297","Serialize and Deserialize Binary Tree","Hard","Trees","Tree Construction & Serialization","Amazon, Facebook, Google, LinkedIn","High","BNGS",""),
("428","Serialize and Deserialize N-ary Tree","Hard","Trees","Tree Construction & Serialization","Facebook, Google","Low","","P"),

# ============================== BST ==============================
# --- Pattern: BST Search, Insert & Delete ---
("700","Search in a Binary Search Tree","Easy","BST","BST Search, Insert & Delete","Amazon, Google","Medium","",""),
("108","Convert Sorted Array to Binary Search Tree","Easy","BST","BST Search, Insert & Delete","Amazon, Google, Facebook","Medium","G",""),
("701","Insert into a Binary Search Tree","Medium","BST","BST Search, Insert & Delete","Amazon, Google","Medium","S",""),
("450","Delete Node in a BST","Medium","BST","BST Search, Insert & Delete","Amazon, Google, Facebook","Medium","S",""),
("109","Convert Sorted List to Binary Search Tree","Medium","BST","BST Search, Insert & Delete","Amazon, Google","Low","",""),

# --- Pattern: BST Inorder Property ---
("530","Minimum Absolute Difference in BST","Easy","BST","BST Inorder Property","Amazon, Google","Low","",""),
("501","Find Mode in Binary Search Tree","Easy","BST","BST Inorder Property","Amazon, Google","Low","",""),
("653","Two Sum IV - Input is a BST","Easy","BST","BST Inorder Property","Amazon, Facebook","Medium","",""),
("98","Validate Binary Search Tree","Medium","BST","BST Inorder Property","Amazon, Facebook, Microsoft, Google","High","BNGS",""),
("230","Kth Smallest Element in a BST","Medium","BST","BST Inorder Property","Amazon, Facebook, Google, Uber","High","BNGS",""),
("285","Inorder Successor in BST","Medium","BST","BST Inorder Property","Facebook, Amazon, Microsoft","High","S","P"),
("99","Recover Binary Search Tree","Medium","BST","BST Inorder Property","Amazon, Facebook, Google","Medium","S",""),

# --- Pattern: BST Ancestor & Range Queries ---
("235","Lowest Common Ancestor of a Binary Search Tree","Medium","BST","BST Ancestor & Range Queries","Amazon, Facebook, LinkedIn","High","BNGS",""),
("938","Range Sum of BST","Easy","BST","BST Ancestor & Range Queries","Amazon, Facebook, Google","Medium","",""),
("1382","Balance a Binary Search Tree","Medium","BST","BST Ancestor & Range Queries","Amazon, Google","Low","",""),
("270","Closest Binary Search Tree Value","Easy","BST","BST Ancestor & Range Queries","Amazon, Google, Facebook","Medium","","P"),
("272","Closest Binary Search Tree Value II","Hard","BST","BST Ancestor & Range Queries","Google, Facebook","Low","","P"),

# ============================== HEAP ==============================
# --- Pattern: Top-K Elements ---
("703","Kth Largest Element in a Stream","Easy","Heap","Top-K Elements","Amazon, Facebook, Google","High","N",""),
("1046","Last Stone Weight","Easy","Heap","Top-K Elements","Amazon, Google","Medium","NG",""),
("347","Top K Frequent Elements","Medium","Heap","Top-K Elements","Amazon, Facebook, Google, Uber","High","BNGS",""),
("692","Top K Frequent Words","Medium","Heap","Top-K Elements","Amazon, Facebook, Bloomberg","High","",""),
("621","Task Scheduler","Medium","Heap","Top-K Elements","Facebook, Amazon, Google","High","NG",""),
("767","Reorganize String","Medium","Heap","Top-K Elements","Facebook, Amazon, Google","High","",""),
("1405","Longest Happy String","Medium","Heap","Top-K Elements","Amazon, Google","Low","",""),

# --- Pattern: Two Heaps (Median / Balanced Split) ---
("295","Find Median from Data Stream","Hard","Heap","Two Heaps (Median / Balanced Split)","Amazon, Google, Facebook, Microsoft","High","BNGS",""),
("480","Sliding Window Median","Hard","Heap","Two Heaps (Median / Balanced Split)","Amazon, Google, Facebook","Medium","",""),
("502","IPO","Hard","Heap","Two Heaps (Median / Balanced Split)","Amazon, Google","Medium","",""),

# --- Pattern: K-Way Merge ---
("23","Merge k Sorted Lists","Hard","Heap","K-Way Merge","Amazon, Facebook, Google, Microsoft","High","BNGS",""),
("373","Find K Pairs with Smallest Sums","Medium","Heap","K-Way Merge","Amazon, Google, LinkedIn","Medium","",""),
("632","Smallest Range Covering Elements from K Lists","Hard","Heap","K-Way Merge","Amazon, Google","Medium","",""),

# --- Pattern: Heap for Greedy Scheduling ---
("1834","Single-Threaded CPU","Medium","Heap","Heap for Greedy Scheduling","Amazon, Google","Medium","",""),
("1642","Furthest Building You Can Reach","Medium","Heap","Heap for Greedy Scheduling","Amazon, Google","Medium","",""),
("2402","Meeting Rooms III","Hard","Heap","Heap for Greedy Scheduling","Amazon, Google","Medium","",""),
("871","Minimum Number of Refueling Stops","Hard","Heap","Heap for Greedy Scheduling","Amazon, Google","Medium","",""),

# ============================== TRIE ==============================
# --- Pattern: Trie Construction & Prefix Search ---
("208","Implement Trie (Prefix Tree)","Medium","Trie","Trie Construction & Prefix Search","Amazon, Google, Facebook, Microsoft","High","BNGS",""),
("677","Map Sum Pairs","Medium","Trie","Trie Construction & Prefix Search","Amazon, Google","Low","",""),
("720","Longest Word in Dictionary","Medium","Trie","Trie Construction & Prefix Search","Google, Amazon","Medium","",""),
("648","Replace Words","Medium","Trie","Trie Construction & Prefix Search","Amazon, Google","Medium","",""),
("1268","Search Suggestions System","Medium","Trie","Trie Construction & Prefix Search","Amazon, Google","High","",""),

# --- Pattern: Trie + Backtracking / Wildcards ---
("211","Design Add and Search Words Data Structure","Medium","Trie","Trie + Backtracking / Wildcards","Amazon, Facebook, Google","High","BNGS",""),
("212","Word Search II","Hard","Trie","Trie + Backtracking / Wildcards","Amazon, Microsoft, Google, Uber","High","BNGS",""),
("745","Prefix and Suffix Search","Hard","Trie","Trie + Backtracking / Wildcards","Google, Amazon","Low","",""),

# --- Pattern: Bitwise Trie (XOR Trie) ---
("421","Maximum XOR of Two Numbers in an Array","Medium","Trie","Bitwise Trie (XOR Trie)","Amazon, Google","Medium","S",""),
("1707","Maximum XOR With an Element From Array","Hard","Trie","Bitwise Trie (XOR Trie)","Google, Amazon","Low","S",""),

# ============================== BIT MANIPULATION ==============================
# --- Pattern: Bit Basics & Counting ---
("191","Number of 1 Bits","Easy","Bit Manipulation","Bit Basics & Counting","Amazon, Microsoft, Apple","High","BNGS",""),
("338","Counting Bits","Easy","Bit Manipulation","Bit Basics & Counting","Amazon, Facebook, Google","High","BNGS",""),
("190","Reverse Bits","Easy","Bit Manipulation","Bit Basics & Counting","Amazon, Apple, Microsoft","High","BNGS",""),
("231","Power of Two","Easy","Bit Manipulation","Bit Basics & Counting","Amazon, Google","Medium","S",""),
("342","Power of Four","Easy","Bit Manipulation","Bit Basics & Counting","Amazon, Google","Low","",""),
("461","Hamming Distance","Easy","Bit Manipulation","Bit Basics & Counting","Facebook, Amazon","Medium","",""),

# --- Pattern: XOR Tricks ---
("136","Single Number","Easy","Bit Manipulation","XOR Tricks","Amazon, Google, Facebook","High","GS",""),
("1720","Decode XORed Array","Easy","Bit Manipulation","XOR Tricks","Amazon","Low","",""),
("137","Single Number II","Medium","Bit Manipulation","XOR Tricks","Amazon, Google","Medium","S",""),
("260","Single Number III","Medium","Bit Manipulation","XOR Tricks","Amazon, Google","Medium","S",""),
("1310","XOR Queries of a Subarray","Medium","Bit Manipulation","XOR Tricks","Amazon, Google","Low","",""),

# --- Pattern: Bit Arithmetic & Masking ---
("371","Sum of Two Integers","Medium","Bit Manipulation","Bit Arithmetic & Masking","Amazon, Google, Microsoft","Medium","BNG",""),
("29","Divide Two Integers","Medium","Bit Manipulation","Bit Arithmetic & Masking","Amazon, Microsoft, Facebook","Medium","S",""),
("201","Bitwise AND of Numbers Range","Medium","Bit Manipulation","Bit Arithmetic & Masking","Amazon, Google","Low","",""),
("89","Gray Code","Medium","Bit Manipulation","Bit Arithmetic & Masking","Amazon, Google","Low","",""),

# --- Pattern: Bitmask Enumeration / Bitmask DP ---
("1863","Sum of All Subset XOR Totals","Easy","Bit Manipulation","Bitmask Enumeration / Bitmask DP","Amazon","Low","",""),
("464","Can I Win","Medium","Bit Manipulation","Bitmask Enumeration / Bitmask DP","Google, Amazon","Low","",""),
("1125","Smallest Sufficient Team","Hard","Bit Manipulation","Bitmask Enumeration / Bitmask DP","Google, Amazon","Medium","",""),
("2035","Partition Array Into Two Arrays to Minimize Sum Difference","Hard","Bit Manipulation","Bitmask Enumeration / Bitmask DP","Google","Low","",""),

# ============================== RECURSION ==============================
# --- Pattern: Recursion Fundamentals ---
("509","Fibonacci Number","Easy","Recursion","Recursion Fundamentals","Amazon, Google","Medium","",""),
("1137","N-th Tribonacci Number","Easy","Recursion","Recursion Fundamentals","Amazon","Low","",""),
("326","Power of Three","Easy","Recursion","Recursion Fundamentals","Amazon, Google","Low","",""),
("50","Pow(x, n)","Medium","Recursion","Recursion Fundamentals","Amazon, Facebook, Google, LinkedIn","High","NGS",""),
("779","K-th Symbol in Grammar","Medium","Recursion","Recursion Fundamentals","Amazon, Google","Medium","",""),
("1823","Find the Winner of the Circular Game (Josephus)","Medium","Recursion","Recursion Fundamentals","Amazon, Microsoft","Medium","",""),

# --- Pattern: Divide & Conquer ---
("241","Different Ways to Add Parentheses","Medium","Recursion","Divide & Conquer","Google, Amazon","Low","",""),
("95","Unique Binary Search Trees II","Medium","Recursion","Divide & Conquer","Amazon, Google","Medium","",""),
("894","All Possible Full Binary Trees","Medium","Recursion","Divide & Conquer","Amazon, Google","Low","",""),
("427","Construct Quad Tree","Medium","Recursion","Divide & Conquer","Google, Facebook","Low","",""),

# --- Pattern: Recursion on Strings & Subsequences ---
("784","Letter Case Permutation","Medium","Recursion","Recursion on Strings & Subsequences","Amazon, Google","Medium","S",""),
("2044","Count Number of Maximum Bitwise-OR Subsets","Medium","Recursion","Recursion on Strings & Subsequences","Amazon, Google","Low","",""),
("386","Lexicographical Numbers","Medium","Recursion","Recursion on Strings & Subsequences","Amazon, Google, Microsoft","Medium","",""),

# ============================== BACKTRACKING ==============================
# --- Pattern: Subsets & Combinations ---
("78","Subsets","Medium","Backtracking","Subsets & Combinations","Amazon, Facebook, Google","High","NGS",""),
("90","Subsets II","Medium","Backtracking","Subsets & Combinations","Amazon, Facebook","High","NGS",""),
("77","Combinations","Medium","Backtracking","Subsets & Combinations","Amazon, Google","Medium","G",""),
("39","Combination Sum","Medium","Backtracking","Subsets & Combinations","Amazon, Facebook, Uber","High","BNGS",""),
("40","Combination Sum II","Medium","Backtracking","Subsets & Combinations","Amazon, Facebook","High","NS",""),
("216","Combination Sum III","Medium","Backtracking","Subsets & Combinations","Amazon, Google","Medium","",""),

# --- Pattern: Permutations & Arrangements ---
("46","Permutations","Medium","Backtracking","Permutations & Arrangements","Amazon, Microsoft, Facebook","High","NGS",""),
("47","Permutations II","Medium","Backtracking","Permutations & Arrangements","Amazon, Microsoft","Medium","NS",""),
("60","Permutation Sequence","Hard","Backtracking","Permutations & Arrangements","Amazon, Google","Medium","S",""),
("267","Palindrome Permutation II","Medium","Backtracking","Permutations & Arrangements","Google, Facebook","Low","","P"),

# --- Pattern: Grid & Board Backtracking ---
("79","Word Search","Medium","Backtracking","Grid & Board Backtracking","Amazon, Microsoft, Facebook, Bloomberg","High","BNGS",""),
("51","N-Queens","Hard","Backtracking","Grid & Board Backtracking","Amazon, Google, Facebook","High","NGS",""),
("52","N-Queens II","Hard","Backtracking","Grid & Board Backtracking","Amazon, Google","Medium","N",""),
("37","Sudoku Solver","Hard","Backtracking","Grid & Board Backtracking","Amazon, Google, Uber","Medium","S",""),
("980","Unique Paths III","Hard","Backtracking","Grid & Board Backtracking","Amazon, Google","Low","",""),

# --- Pattern: String Building & Constraint Backtracking ---
("17","Letter Combinations of a Phone Number","Medium","Backtracking","String Building & Constraint Backtracking","Amazon, Facebook, Google, Uber","High","NGS",""),
("22","Generate Parentheses","Medium","Backtracking","String Building & Constraint Backtracking","Amazon, Google, Facebook","High","NGS",""),
("93","Restore IP Addresses","Medium","Backtracking","String Building & Constraint Backtracking","Amazon, Facebook","Medium","",""),
("698","Partition to K Equal Sum Subsets","Medium","Backtracking","String Building & Constraint Backtracking","Amazon, Google, Uber","Medium","",""),
("282","Expression Add Operators","Hard","Backtracking","String Building & Constraint Backtracking","Google, Facebook, Amazon","Medium","",""),
("301","Remove Invalid Parentheses","Hard","Backtracking","String Building & Constraint Backtracking","Facebook, Amazon, Google","High","",""),

# ============================== GREEDY ==============================
# --- Pattern: Jump & Reachability Greedy ---
("55","Jump Game","Medium","Greedy","Jump & Reachability Greedy","Amazon, Facebook, Microsoft","High","BNGS",""),
("45","Jump Game II","Medium","Greedy","Jump & Reachability Greedy","Amazon, Facebook, Google","High","NGS",""),
("1306","Jump Game III","Medium","Greedy","Jump & Reachability Greedy","Amazon, Google","Medium","",""),
("134","Gas Station","Medium","Greedy","Jump & Reachability Greedy","Amazon, Google, Microsoft","High","NGS",""),

# --- Pattern: Sorting-Based Greedy ---
("455","Assign Cookies","Easy","Greedy","Sorting-Based Greedy","Amazon","Low","S",""),
("1005","Maximize Sum Of Array After K Negations","Easy","Greedy","Sorting-Based Greedy","Amazon","Low","",""),
("881","Boats to Save People","Medium","Greedy","Sorting-Based Greedy","Amazon, Google","Medium","",""),
("1029","Two City Scheduling","Medium","Greedy","Sorting-Based Greedy","Amazon, Google, Goldman Sachs","High","",""),
("846","Hand of Straights","Medium","Greedy","Sorting-Based Greedy","Google, Amazon","Medium","N",""),
("630","Course Schedule III","Hard","Greedy","Sorting-Based Greedy","Google, Amazon","Medium","",""),

# --- Pattern: Greedy on Strings & Numbers ---
("605","Can Place Flowers","Easy","Greedy","Greedy on Strings & Numbers","Amazon, LinkedIn","Medium","",""),
("860","Lemonade Change","Easy","Greedy","Greedy on Strings & Numbers","Amazon","Low","S",""),
("12","Integer to Roman","Medium","Greedy","Greedy on Strings & Numbers","Amazon, Microsoft, Facebook","Medium","N",""),
("649","Dota2 Senate","Medium","Greedy","Greedy on Strings & Numbers","Amazon","Low","",""),
("738","Monotone Increasing Digits","Medium","Greedy","Greedy on Strings & Numbers","Google, Amazon","Low","",""),
("135","Candy","Hard","Greedy","Greedy on Strings & Numbers","Amazon, Google, Microsoft","Medium","S",""),

# --- Pattern: Stock / Profit Greedy ---
("122","Best Time to Buy and Sell Stock II","Medium","Greedy","Stock / Profit Greedy","Amazon, Microsoft, Google","High","GS",""),
("1710","Maximum Units on a Truck","Easy","Greedy","Stock / Profit Greedy","Amazon","High","",""),
("714","Best Time to Buy and Sell Stock with Transaction Fee","Medium","Greedy","Stock / Profit Greedy","Amazon, Facebook, Google","Medium","",""),
]
