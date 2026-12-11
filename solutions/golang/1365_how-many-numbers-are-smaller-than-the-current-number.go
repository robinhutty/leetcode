func smallerNumbersThanCurrent(nums []int) []int {
	var out []int
	for i := 0; i < len(nums); i++ {
		out = append(out, 0)
		for j := 0; j < len(nums); j++ {
			if nums[j] < nums[i] {
				out[i]++
			}
		}
	}
	return out
}
