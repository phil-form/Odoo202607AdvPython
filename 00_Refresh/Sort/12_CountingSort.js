/**
 * Best : O(n+ k)
 * Average : O(n+ k)
 * Worst : O(n+ k)
 * 
 * Space complexity O(k)
 */

function countSort(arr)
{
    var max = Math.max.apply(Math, arr);
    var min = Math.min.apply(Math, arr);
 
    var range = max - min + 1;
    
    var count = Array.from({length: range}, (_, i) => 0);
    var output = Array.from({length: arr.length}, (_, i) => 0);

    for (i = 0; i < arr.length; i++) {
        count[arr[i] - min]++;
    }
 
    for (i = 1; i < count.length; i++) {
        count[i] += count[i - 1];
    }
 
    for (i = arr.length - 1; i >= 0; i--) {
        output[count[arr[i] - min] - 1] = arr[i];
        count[arr[i] - min]--;
    }
 
    for (i = 0; i < arr.length; i++) {
        arr[i] = output[i];
    }
}