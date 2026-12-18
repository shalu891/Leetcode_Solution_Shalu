class Solution(object):
    def minimumCost(self, nums, cost, k):
        n = len(nums)
        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        
        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]
            
        dp = [float('inf')] * (n + 1)
        dp[n] = 0
        total_cost = pref_cost[n]
        
        for i in range(n - 1, -1, -1):
            suffix_cost = total_cost - pref_cost[i]
            for j in range(i, n):
                sub_cost = pref_nums[j + 1] * (pref_cost[j + 1] - pref_cost[i]) + k * suffix_cost + dp[j + 1]
                if sub_cost < dp[i]:
                    dp[i] = sub_cost
                    
        return dp[0]