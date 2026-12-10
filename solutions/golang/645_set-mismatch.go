import (
	"slices"
)

func findErrorNums(nums []int) []int {
	var out, seen []int
	var dupe, missing int

	for i := 0; i < len(nums); i++ {
		if slices.Contains(seen, nums[i]) {
			dupe = nums[i]
		}
		seen = append(seen, nums[i])
		if !slices.Contains(nums, i+1) {
			missing = i + 1
		}
	}

	out = append(out, dupe)
	out = append(out, missing)
	return out
}
