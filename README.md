# Teemo-Attacking
Leetcode Problem #495. 

# Teemo Attacking

Teemo, our Yordle marksman, is attacking an enemy champion, Ashe, using poison attacks! Each of Teemo's attacks poisons Ashe for a **fixed number of seconds**. However, if an attack occurs **before** the poison from the previous attack wears off, the poison timer is **reset**, not extended.

## Problem Description

When Teemo attacks Ashe at a given second `t`, she becomes poisoned for `duration` seconds — that is, for all seconds from **`t` to `t + duration - 1`** (inclusive). If another attack occurs **during** this poison interval, the timer resets from the new attack time.

You are given:
- A **non-decreasing list** of attack times: `timeSeries`
- An **integer** `duration` representing how long each attack's poison lasts

### Objective:
Return the **total number of seconds** Ashe is poisoned.

---
