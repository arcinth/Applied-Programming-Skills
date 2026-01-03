# Best Time to Buy and Sell Stock II

## Problem Statement
You are given an array `prices` where `prices[i]` is the price of a stock on day `i`.

You may complete as many transactions as you like (buy one and sell one share of the stock multiple times).
However, you may not hold more than one share at a time.

## Approach
- Traverse the array
- Add profit whenever today’s price is greater than yesterday’s price
- This accumulates all profitable transactions

## Time Complexity
O(n)

## Space Complexity
O(1)
