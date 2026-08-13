# -*- coding: utf-8 -*-
"""
DSA Tracker question bank - PART 3
Topics: Graph, Union Find, Topological Sort, Shortest Path, MST,
        DP (1D, 2D, LIS, LCS, Knapsack), Tree DP, Digit DP, Math, Design, Misc
"""

PART3 = [
# ============================== GRAPH ==============================
# --- Pattern: Grid DFS / Flood Fill ---
("733","Flood Fill","Easy","Graph","Grid DFS / Flood Fill","Amazon, Facebook, Google","High","G",""),
("200","Number of Islands","Medium","Graph","Grid DFS / Flood Fill","Amazon, Google, Facebook, Microsoft","High","BNGS",""),
("695","Max Area of Island","Medium","Graph","Grid DFS / Flood Fill","Amazon, Facebook, Google","High","N",""),
("130","Surrounded Regions","Medium","Graph","Grid DFS / Flood Fill","Amazon, Google, Microsoft","Medium","NS",""),
("417","Pacific Atlantic Water Flow","Medium","Graph","Grid DFS / Flood Fill","Amazon, Google, Facebook","High","BNGS",""),
("1020","Number of Enclaves","Medium","Graph","Grid DFS / Flood Fill","Amazon, Google","Medium","S",""),
("1254","Number of Closed Islands","Medium","Graph","Grid DFS / Flood Fill","Amazon, Google","Medium","",""),
("827","Making A Large Island","Hard","Graph","Grid DFS / Flood Fill","Amazon, Google","Medium","",""),

# --- Pattern: Multi-Source BFS ---
("994","Rotting Oranges","Medium","Graph","Multi-Source BFS","Amazon, Google, Microsoft","High","NGS",""),
("542","01 Matrix","Medium","Graph","Multi-Source BFS","Amazon, Google, Facebook","High","S",""),
("286","Walls and Gates","Medium","Graph","Multi-Source BFS","Facebook, Amazon, Google","High","N","P"),
("934","Shortest Bridge","Medium","Graph","Multi-Source BFS","Amazon, Google","Medium","",""),
("1091","Shortest Path in Binary Matrix","Medium","Graph","Multi-Source BFS","Amazon, Facebook, Google","High","",""),

# --- Pattern: Graph Traversal on Adjacency List ---
("997","Find the Town Judge","Easy","Graph","Traversal on Adjacency List","Amazon, Google","Medium","",""),
("1971","Find if Path Exists in Graph","Easy","Graph","Traversal on Adjacency List","Amazon, Google","Medium","",""),
("133","Clone Graph","Medium","Graph","Traversal on Adjacency List","Facebook, Amazon, Google, Microsoft","High","BNGS",""),
("797","All Paths From Source to Target","Medium","Graph","Traversal on Adjacency List","Amazon, Google, Facebook","Medium","",""),
("841","Keys and Rooms","Medium","Graph","Traversal on Adjacency List","Amazon, Google","Medium","",""),
("1466","Reorder Routes to Make All Paths Lead to the City Zero","Medium","Graph","Traversal on Adjacency List","Amazon, Google","Medium","",""),
("399","Evaluate Division","Medium","Graph","Traversal on Adjacency List","Google, Facebook, Amazon, Uber","High","",""),

# --- Pattern: Bipartite & Coloring ---
("785","Is Graph Bipartite?","Medium","Graph","Bipartite & Graph Coloring","Amazon, Google, Facebook","High","",""),
("886","Possible Bipartition","Medium","Graph","Bipartite & Graph Coloring","Amazon, Google","Medium","",""),
("1042","Flower Planting With No Adjacent","Medium","Graph","Bipartite & Graph Coloring","Amazon, Google","Low","",""),

# --- Pattern: BFS Shortest Transformation ---
("752","Open the Lock","Medium","Graph","BFS Shortest Transformation","Amazon, Google, Uber","Medium","",""),
("909","Snakes and Ladders","Medium","Graph","BFS Shortest Transformation","Amazon, Google","Low","",""),
("127","Word Ladder","Hard","Graph","BFS Shortest Transformation","Amazon, Google, Facebook, LinkedIn","High","NGS",""),
("126","Word Ladder II","Hard","Graph","BFS Shortest Transformation","Amazon, Google, Facebook","Medium","S",""),
("815","Bus Routes","Hard","Graph","BFS Shortest Transformation","Google, Amazon, Uber","Medium","",""),

# --- Pattern: Cycle Detection & Advanced Graph ---
("802","Find Eventual Safe States","Medium","Graph","Cycle Detection & Advanced Graph","Amazon, Google","Medium","S",""),
("332","Reconstruct Itinerary","Hard","Graph","Cycle Detection & Advanced Graph","Google, Amazon, Uber","Medium","N",""),
("1192","Critical Connections in a Network (Tarjan)","Hard","Graph","Cycle Detection & Advanced Graph","Amazon, Google, Facebook","High","",""),

# ============================== UNION FIND ==============================
# --- Pattern: Connected Components ---
("547","Number of Provinces","Medium","Union Find","Connected Components","Amazon, Google, Facebook","High","NS",""),
("323","Number of Connected Components in an Undirected Graph","Medium","Union Find","Connected Components","Amazon, Google, Facebook","High","BN","P"),
("1319","Number of Operations to Make Network Connected","Medium","Union Find","Connected Components","Amazon, Google","Medium","",""),
("2316","Count Unreachable Pairs of Nodes in an Undirected Graph","Medium","Union Find","Connected Components","Amazon, Google","Low","",""),

# --- Pattern: Cycle Detection with DSU ---
("684","Redundant Connection","Medium","Union Find","Cycle Detection with DSU","Amazon, Google, Facebook","High","N",""),
("261","Graph Valid Tree","Medium","Union Find","Cycle Detection with DSU","Google, Amazon, Facebook","High","BN","P"),
("685","Redundant Connection II","Hard","Union Find","Cycle Detection with DSU","Google, Amazon","Low","",""),

# --- Pattern: DSU for Grouping & Merging ---
("990","Satisfiability of Equality Equations","Medium","Union Find","DSU for Grouping & Merging","Amazon, Google, Facebook","Medium","",""),
("721","Accounts Merge","Medium","Union Find","DSU for Grouping & Merging","Amazon, Facebook, Google","High","",""),
("839","Similar String Groups","Hard","Union Find","DSU for Grouping & Merging","Amazon, Google","Low","",""),
("305","Number of Islands II","Hard","Union Find","DSU for Grouping & Merging","Google, Amazon, Facebook","Medium","","P"),
("947","Most Stones Removed with Same Row or Column","Medium","Union Find","DSU for Grouping & Merging","Amazon, Google","Medium","",""),

# ============================== TOPOLOGICAL SORT ==============================
# --- Pattern: Kahn's Algorithm (BFS Topo Sort) ---
("207","Course Schedule","Medium","Topological Sort","Kahn's Algorithm (BFS Topo Sort)","Amazon, Google, Facebook, Microsoft","High","BNGS",""),
("210","Course Schedule II","Medium","Topological Sort","Kahn's Algorithm (BFS Topo Sort)","Amazon, Google, Facebook","High","BNGS",""),
("310","Minimum Height Trees","Medium","Topological Sort","Kahn's Algorithm (BFS Topo Sort)","Amazon, Google","Medium","",""),
("1136","Parallel Courses","Medium","Topological Sort","Kahn's Algorithm (BFS Topo Sort)","Amazon, Google","Low","","P"),
("2115","Find All Possible Recipes from Given Supplies","Medium","Topological Sort","Kahn's Algorithm (BFS Topo Sort)","Amazon, Google","Medium","",""),

# --- Pattern: DFS Topological Sort & Ordering ---
("269","Alien Dictionary","Hard","Topological Sort","DFS Topo Sort & Ordering","Amazon, Google, Facebook, Airbnb","High","BNS","P"),
("329","Longest Increasing Path in a Matrix","Hard","Topological Sort","DFS Topo Sort & Ordering","Google, Amazon, Facebook","High","",""),
("1857","Largest Color Value in a Directed Graph","Hard","Topological Sort","DFS Topo Sort & Ordering","Amazon, Google","Low","",""),
("2392","Build a Matrix With Conditions","Hard","Topological Sort","DFS Topo Sort & Ordering","Google, Amazon","Low","",""),

# ============================== SHORTEST PATH ==============================
# --- Pattern: Dijkstra's Algorithm ---
("743","Network Delay Time","Medium","Shortest Path","Dijkstra's Algorithm","Amazon, Google, Facebook","High","N",""),
("1514","Path with Maximum Probability","Medium","Shortest Path","Dijkstra's Algorithm","Amazon, Google","Medium","",""),
("1631","Path With Minimum Effort","Medium","Shortest Path","Dijkstra's Algorithm","Amazon, Google, Microsoft","High","",""),
("1976","Number of Ways to Arrive at Destination","Medium","Shortest Path","Dijkstra's Algorithm","Amazon, Google","Medium","",""),
("778","Swim in Rising Water","Hard","Shortest Path","Dijkstra's Algorithm","Amazon, Google","Medium","N",""),
("2812","Find the Safest Path in a Grid","Medium","Shortest Path","Dijkstra's Algorithm","Google, Amazon","Low","",""),

# --- Pattern: Bellman-Ford & K-Stop Constraints ---
("787","Cheapest Flights Within K Stops","Medium","Shortest Path","Bellman-Ford & K-Stop Constraints","Amazon, Google, Facebook, Uber","High","NS",""),
("1928","Minimum Cost to Reach Destination in Time","Hard","Shortest Path","Bellman-Ford & K-Stop Constraints","Google, Amazon","Low","",""),

# --- Pattern: Floyd-Warshall (All Pairs) ---
("1334","Find the City With the Smallest Number of Neighbors at a Threshold Distance","Medium","Shortest Path","Floyd-Warshall (All Pairs)","Amazon, Google","Medium","S",""),
("847","Shortest Path Visiting All Nodes","Hard","Shortest Path","Floyd-Warshall (All Pairs)","Google, Amazon","Medium","",""),

# ============================== MST ==============================
# --- Pattern: Kruskal's & Prim's Algorithm ---
("1584","Min Cost to Connect All Points","Medium","MST","Kruskal's & Prim's Algorithm","Amazon, Google, Microsoft","High","N",""),
("1135","Connecting Cities With Minimum Cost","Medium","MST","Kruskal's & Prim's Algorithm","Amazon, Google","Medium","","P"),
("1168","Optimize Water Distribution in a Village","Hard","MST","Kruskal's & Prim's Algorithm","Google, Amazon","Low","","P"),
("1489","Find Critical and Pseudo-Critical Edges in Minimum Spanning Tree","Hard","MST","Kruskal's & Prim's Algorithm","Google, Amazon","Low","",""),

# ============================== DYNAMIC PROGRAMMING - 1D ==============================
# --- Pattern: Fibonacci-Style / Linear DP ---
("70","Climbing Stairs","Easy","DP - 1D","Fibonacci-Style / Linear DP","Amazon, Google, Adobe, Microsoft","High","BNGS",""),
("746","Min Cost Climbing Stairs","Easy","DP - 1D","Fibonacci-Style / Linear DP","Amazon, Google","High","NGS",""),
("198","House Robber","Medium","DP - 1D","Fibonacci-Style / Linear DP","Amazon, Google, Microsoft","High","BNGS",""),
("213","House Robber II","Medium","DP - 1D","Fibonacci-Style / Linear DP","Amazon, Google, Microsoft","High","BNGS",""),
("740","Delete and Earn","Medium","DP - 1D","Fibonacci-Style / Linear DP","Amazon, Google","Medium","",""),
("91","Decode Ways","Medium","DP - 1D","Fibonacci-Style / Linear DP","Facebook, Amazon, Google, Microsoft","High","BNGS",""),
("2266","Count Number of Texts","Medium","DP - 1D","Fibonacci-Style / Linear DP","Amazon, Google","Low","",""),

# --- Pattern: Unbounded Choice DP (Coin Change / Word Break) ---
("322","Coin Change","Medium","DP - 1D","Unbounded Choice DP","Amazon, Google, Facebook, Uber","High","BNGS",""),
("518","Coin Change II","Medium","DP - 1D","Unbounded Choice DP","Amazon, Google, Facebook","High","NS",""),
("279","Perfect Squares","Medium","DP - 1D","Unbounded Choice DP","Amazon, Google, Microsoft","Medium","S",""),
("139","Word Break","Medium","DP - 1D","Unbounded Choice DP","Amazon, Google, Facebook, Uber","High","BNGS",""),
("377","Combination Sum IV","Medium","DP - 1D","Unbounded Choice DP","Amazon, Google, Facebook","High","BNS",""),
("983","Minimum Cost For Tickets","Medium","DP - 1D","Unbounded Choice DP","Amazon, Google","Medium","",""),
("140","Word Break II","Hard","DP - 1D","Unbounded Choice DP","Amazon, Google, Facebook","Medium","S",""),

# --- Pattern: Stock Trading DP (State Machine) ---
("309","Best Time to Buy and Sell Stock with Cooldown","Medium","DP - 1D","Stock Trading DP (State Machine)","Amazon, Google, Facebook","High","NS",""),
("123","Best Time to Buy and Sell Stock III","Hard","DP - 1D","Stock Trading DP (State Machine)","Amazon, Google, Microsoft","Medium","S",""),
("188","Best Time to Buy and Sell Stock IV","Hard","DP - 1D","Stock Trading DP (State Machine)","Amazon, Google, Facebook","Medium","S",""),

# ============================== DYNAMIC PROGRAMMING - 2D ==============================
# --- Pattern: Grid Path DP ---
("62","Unique Paths","Medium","DP - 2D","Grid Path DP","Amazon, Google, Facebook, Bloomberg","High","BNGS",""),
("63","Unique Paths II","Medium","DP - 2D","Grid Path DP","Amazon, Google, Microsoft","High","S",""),
("64","Minimum Path Sum","Medium","DP - 2D","Grid Path DP","Amazon, Google, Facebook","High","GS",""),
("120","Triangle","Medium","DP - 2D","Grid Path DP","Amazon, Google, Adobe","Medium","S",""),
("931","Minimum Falling Path Sum","Medium","DP - 2D","Grid Path DP","Amazon, Google","Medium","S",""),
("174","Dungeon Game","Hard","DP - 2D","Grid Path DP","Amazon, Google, Microsoft","Medium","",""),
("1463","Cherry Pickup II","Hard","DP - 2D","Grid Path DP","Amazon, Google","Medium","S",""),
("741","Cherry Pickup","Hard","DP - 2D","Grid Path DP","Google, Amazon","Low","",""),

# --- Pattern: Square / Rectangle DP ---
("221","Maximal Square","Medium","DP - 2D","Square / Rectangle DP","Amazon, Google, Facebook","High","GS",""),
("1277","Count Square Submatrices with All Ones","Medium","DP - 2D","Square / Rectangle DP","Amazon, Google","Medium","",""),
("1504","Count Submatrices With All Ones","Medium","DP - 2D","Square / Rectangle DP","Amazon, Google","Medium","",""),

# --- Pattern: Matrix Chain / Partition DP ---
("312","Burst Balloons","Hard","DP - 2D","Matrix Chain / Partition DP","Amazon, Google, Facebook","Medium","NS",""),
("1547","Minimum Cost to Cut a Stick","Hard","DP - 2D","Matrix Chain / Partition DP","Amazon, Google","Medium","S",""),
("1039","Minimum Score Triangulation of Polygon","Medium","DP - 2D","Matrix Chain / Partition DP","Google, Amazon","Low","S",""),
("1000","Minimum Cost to Merge Stones","Hard","DP - 2D","Matrix Chain / Partition DP","Amazon, Google","Low","S",""),

# ============================== DP - LIS ==============================
# --- Pattern: Longest Increasing Subsequence Family ---
("334","Increasing Triplet Subsequence","Medium","DP - LIS","Longest Increasing Subsequence Family","Amazon, Facebook, Google","Medium","",""),
("300","Longest Increasing Subsequence","Medium","DP - LIS","Longest Increasing Subsequence Family","Amazon, Google, Microsoft, Facebook","High","BNGS",""),
("673","Number of Longest Increasing Subsequence","Medium","DP - LIS","Longest Increasing Subsequence Family","Amazon, Google","Medium","S",""),
("368","Largest Divisible Subset","Medium","DP - LIS","Longest Increasing Subsequence Family","Amazon, Google","Medium","S",""),
("646","Maximum Length of Pair Chain","Medium","DP - LIS","Longest Increasing Subsequence Family","Amazon, Google","Low","",""),
("1626","Best Team With No Conflicts","Medium","DP - LIS","Longest Increasing Subsequence Family","Amazon, Google","Low","",""),
("354","Russian Doll Envelopes","Hard","DP - LIS","Longest Increasing Subsequence Family","Amazon, Google, Microsoft","Medium","S",""),
("1691","Maximum Height by Stacking Cuboids","Hard","DP - LIS","Longest Increasing Subsequence Family","Google, Amazon","Low","",""),

# ============================== DP - LCS ==============================
# --- Pattern: Two-String DP (LCS Family) ---
("1143","Longest Common Subsequence","Medium","DP - LCS","Two-String DP (LCS Family)","Amazon, Google, Microsoft","High","BNGS",""),
("583","Delete Operation for Two Strings","Medium","DP - LCS","Two-String DP (LCS Family)","Amazon, Google","Medium","S",""),
("712","Minimum ASCII Delete Sum for Two Strings","Medium","DP - LCS","Two-String DP (LCS Family)","Amazon, Google","Low","S",""),
("516","Longest Palindromic Subsequence","Medium","DP - LCS","Two-String DP (LCS Family)","Amazon, Google, Facebook","High","S",""),
("72","Edit Distance","Medium","DP - LCS","Two-String DP (LCS Family)","Amazon, Google, Facebook, Microsoft","High","BNGS",""),
("97","Interleaving String","Medium","DP - LCS","Two-String DP (LCS Family)","Amazon, Google","Medium","NS",""),
("115","Distinct Subsequences","Hard","DP - LCS","Two-String DP (LCS Family)","Amazon, Google, Facebook","Medium","NS",""),

# --- Pattern: String Matching DP (Wildcards / Regex) ---
("44","Wildcard Matching","Hard","DP - LCS","String Matching DP (Wildcards / Regex)","Amazon, Google, Facebook","Medium","S",""),
("10","Regular Expression Matching","Hard","DP - LCS","String Matching DP (Wildcards / Regex)","Amazon, Google, Facebook, Microsoft","High","BNS",""),

# ============================== DP - KNAPSACK ==============================
# --- Pattern: 0/1 Knapsack (Subset Sum Family) ---
("416","Partition Equal Subset Sum","Medium","DP - Knapsack","0/1 Knapsack (Subset Sum Family)","Amazon, Google, Facebook","High","BNGS",""),
("494","Target Sum","Medium","DP - Knapsack","0/1 Knapsack (Subset Sum Family)","Amazon, Google, Facebook","High","NS",""),
("1049","Last Stone Weight II","Medium","DP - Knapsack","0/1 Knapsack (Subset Sum Family)","Amazon, Google","Medium","S",""),
("474","Ones and Zeroes","Medium","DP - Knapsack","0/1 Knapsack (Subset Sum Family)","Amazon, Google","Medium","S",""),
("1155","Number of Dice Rolls With Target Sum","Medium","DP - Knapsack","0/1 Knapsack (Subset Sum Family)","Amazon, Google, Microsoft","Medium","S",""),
("956","Tallest Billboard","Hard","DP - Knapsack","0/1 Knapsack (Subset Sum Family)","Google, Amazon","Low","",""),
("879","Profitable Schemes","Hard","DP - Knapsack","0/1 Knapsack (Subset Sum Family)","Google, Amazon","Low","",""),

# ============================== TREE DP ==============================
# --- Pattern: DP on Trees (Post-order Aggregation) ---
("337","House Robber III","Medium","Tree DP","DP on Trees (Post-order Aggregation)","Amazon, Google, Facebook","High","NS",""),
("979","Distribute Coins in Binary Tree","Medium","Tree DP","DP on Trees (Post-order Aggregation)","Google, Amazon","Medium","",""),
("1373","Maximum Sum BST in Binary Tree","Hard","Tree DP","DP on Trees (Post-order Aggregation)","Amazon, Google","Medium","",""),
("968","Binary Tree Cameras","Hard","Tree DP","DP on Trees (Post-order Aggregation)","Google, Amazon","Medium","",""),
("2246","Longest Path With Different Adjacent Characters","Hard","Tree DP","DP on Trees (Post-order Aggregation)","Amazon, Google","Low","",""),

# --- Pattern: Rerooting Technique ---
("834","Sum of Distances in Tree","Hard","Tree DP","Rerooting Technique","Google, Amazon","Low","",""),
("2477","Minimum Fuel Cost to Report to the Capital","Medium","Tree DP","Rerooting Technique","Amazon, Google","Medium","",""),

# ============================== DIGIT DP ==============================
# --- Pattern: Counting Numbers with Digit Constraints ---
("357","Count Numbers with Unique Digits","Medium","Digit DP","Counting Numbers with Digit Constraints","Google, Amazon","Low","",""),
("788","Rotated Digits","Medium","Digit DP","Counting Numbers with Digit Constraints","Google","Low","",""),
("233","Number of Digit One","Hard","Digit DP","Counting Numbers with Digit Constraints","Google, Amazon","Medium","",""),
("902","Numbers At Most N Given Digit Set","Hard","Digit DP","Counting Numbers with Digit Constraints","Google, Amazon","Low","",""),
("600","Non-negative Integers without Consecutive Ones","Hard","Digit DP","Counting Numbers with Digit Constraints","Google, Amazon","Low","",""),
("1012","Numbers With Repeated Digits","Hard","Digit DP","Counting Numbers with Digit Constraints","Google","Low","",""),
("2376","Count Special Integers","Hard","Digit DP","Counting Numbers with Digit Constraints","Google, Amazon","Low","",""),

# ============================== MATH ==============================
# --- Pattern: Number Theory (Primes, GCD, Factors) ---
("1071","Greatest Common Divisor of Strings","Easy","Math","Number Theory (Primes, GCD, Factors)","Amazon, Google","Medium","",""),
("69","Sqrt(x)","Easy","Math","Number Theory (Primes, GCD, Factors)","Amazon, Facebook, Google","High","G",""),
("367","Valid Perfect Square","Easy","Math","Number Theory (Primes, GCD, Factors)","Amazon, Google","Low","",""),
("263","Ugly Number","Easy","Math","Number Theory (Primes, GCD, Factors)","Amazon, Google","Low","",""),
("204","Count Primes","Medium","Math","Number Theory (Primes, GCD, Factors)","Amazon, Google, Microsoft","Medium","S",""),
("172","Factorial Trailing Zeroes","Medium","Math","Number Theory (Primes, GCD, Factors)","Amazon, Bloomberg","Medium","",""),
("264","Ugly Number II","Medium","Math","Number Theory (Primes, GCD, Factors)","Amazon, Google","Medium","",""),

# --- Pattern: Arithmetic Overflow & Simulation ---
("7","Reverse Integer","Medium","Math","Arithmetic Overflow & Simulation","Amazon, Google, Bloomberg","High","GS",""),
("168","Excel Sheet Column Title","Easy","Math","Arithmetic Overflow & Simulation","Amazon, Microsoft, Facebook","Medium","",""),
("171","Excel Sheet Column Number","Easy","Math","Arithmetic Overflow & Simulation","Amazon, Microsoft","Medium","",""),
("166","Fraction to Recurring Decimal","Medium","Math","Arithmetic Overflow & Simulation","Google, Amazon, Facebook","Medium","",""),
("400","Nth Digit","Medium","Math","Arithmetic Overflow & Simulation","Amazon, Google","Low","",""),

# --- Pattern: Randomized Algorithms & Probability ---
("528","Random Pick with Weight","Medium","Math","Randomized Algorithms & Probability","Amazon, Google, Facebook","High","",""),
("398","Random Pick Index","Medium","Math","Randomized Algorithms & Probability","Facebook, Amazon, Google","Medium","",""),
("384","Shuffle an Array","Medium","Math","Randomized Algorithms & Probability","Amazon, Google, Facebook","Medium","",""),
("470","Implement Rand10() Using Rand7()","Medium","Math","Randomized Algorithms & Probability","Google, Amazon, Facebook","Medium","",""),
("382","Linked List Random Node (Reservoir Sampling)","Medium","Math","Randomized Algorithms & Probability","Google, Amazon, Facebook","Medium","",""),

# --- Pattern: Geometry ---
("836","Rectangle Overlap","Easy","Math","Geometry","Amazon, Google","Low","",""),
("223","Rectangle Area","Medium","Math","Geometry","Amazon, Google","Low","",""),
("593","Valid Square","Medium","Math","Geometry","Amazon, Google","Low","",""),

# ============================== DESIGN ==============================
# --- Pattern: Cache Design ---
("146","LRU Cache","Medium","Design","Cache Design","Amazon, Google, Facebook, Microsoft, Uber","High","BNGS",""),
("460","LFU Cache","Hard","Design","Cache Design","Amazon, Google, Facebook","High","N",""),
("1146","Snapshot Array","Medium","Design","Cache Design","Google, Amazon","Medium","",""),

# --- Pattern: HashMap-Backed Design ---
("705","Design HashSet","Easy","Design","HashMap-Backed Design","Amazon, Google","Medium","",""),
("706","Design HashMap","Easy","Design","HashMap-Backed Design","Amazon, Google, Bloomberg","High","",""),
("380","Insert Delete GetRandom O(1)","Medium","Design","HashMap-Backed Design","Amazon, Google, Facebook, Uber","High","NGS",""),
("981","Time Based Key-Value Store","Medium","Design","HashMap-Backed Design","Amazon, Google, Facebook","High","NG",""),
("355","Design Twitter","Medium","Design","HashMap-Backed Design","Amazon, Twitter, Google","Medium","N",""),

# --- Pattern: System-Style Object Design ---
("359","Logger Rate Limiter","Easy","Design","System-Style Object Design","Google, Amazon, Uber","Medium","","P"),
("348","Design Tic-Tac-Toe","Medium","Design","System-Style Object Design","Amazon, Google, Microsoft","Medium","","P"),
("1188","Design Bounded Blocking Queue","Medium","Design","System-Style Object Design","Amazon, Google","Medium","","P"),
("588","Design In-Memory File System","Hard","Design","System-Style Object Design","Amazon, Google, Facebook","Medium","","P"),
("642","Design Search Autocomplete System","Hard","Design","System-Style Object Design","Amazon, Google, Facebook","Medium","","P"),
("1396","Design Underground System","Medium","Design","System-Style Object Design","Amazon, Google, Uber","High","",""),

# ============================== MISCELLANEOUS INTERVIEW PATTERNS ==============================
# --- Pattern: Segment Tree & Binary Indexed Tree ---
("307","Range Sum Query - Mutable","Medium","Miscellaneous","Segment Tree & Binary Indexed Tree","Amazon, Google, Microsoft","Medium","",""),
("308","Range Sum Query 2D - Mutable","Hard","Miscellaneous","Segment Tree & Binary Indexed Tree","Google, Amazon","Low","","P"),
("327","Count of Range Sum","Hard","Miscellaneous","Segment Tree & Binary Indexed Tree","Google, Amazon","Low","",""),
("699","Falling Squares","Hard","Miscellaneous","Segment Tree & Binary Indexed Tree","Google, Amazon","Low","",""),

# --- Pattern: Game Theory ---
("292","Nim Game","Easy","Miscellaneous","Game Theory","Amazon, Google","Low","",""),
("877","Stone Game","Medium","Miscellaneous","Game Theory","Amazon, Google","Medium","",""),
("486","Predict the Winner","Medium","Miscellaneous","Game Theory","Amazon, Google","Medium","",""),
("1140","Stone Game II","Medium","Miscellaneous","Game Theory","Google, Amazon","Low","",""),

# --- Pattern: Matrix Exponentiation & Combinatorics DP ---
("1220","Count Vowels Permutation","Hard","Miscellaneous","Matrix Exponentiation & Combinatorics DP","Google, Amazon","Low","",""),
("96","Unique Binary Search Trees (Catalan)","Medium","Miscellaneous","Matrix Exponentiation & Combinatorics DP","Amazon, Google","Medium","",""),
("935","Knight Dialer","Medium","Miscellaneous","Matrix Exponentiation & Combinatorics DP","Google, Amazon","Medium","",""),

# --- Pattern: Meet in the Middle & Advanced Search ---
("1755","Closest Subsequence Sum","Hard","Miscellaneous","Meet in the Middle & Advanced Search","Google, Amazon","Low","",""),
("805","Split Array With Same Average","Hard","Miscellaneous","Meet in the Middle & Advanced Search","Google","Low","",""),

# --- Pattern: Concurrency & Multithreading ---
("1114","Print in Order","Easy","Miscellaneous","Concurrency & Multithreading","Amazon, Microsoft","Medium","",""),
("1115","Print FooBar Alternately","Medium","Miscellaneous","Concurrency & Multithreading","Amazon, Microsoft","Medium","",""),
("1117","Building H2O","Medium","Miscellaneous","Concurrency & Multithreading","Amazon, Google","Low","",""),
]
