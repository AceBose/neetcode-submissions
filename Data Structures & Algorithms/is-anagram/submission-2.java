class Solution {
    public boolean isAnagram(String s, String t) {
        Map<Character, Integer> scharCount = new HashMap<>();
        for (char c: s.toCharArray()) {
            scharCount.put(c, scharCount.getOrDefault(c, 0) + 1);
        }

        for (char c: t.toCharArray()) {
            if (!scharCount.containsKey(c)) {
                return false;
            }
            scharCount.put(c, scharCount.get(c) - 1);
            if (scharCount.get(c) < 0) {
                return false;
            }
        }
        int sum  = scharCount.values().stream()
                       .mapToInt(Integer::intValue) // Convert to IntStream
                       .sum();
        return sum == 0;
    }
}
