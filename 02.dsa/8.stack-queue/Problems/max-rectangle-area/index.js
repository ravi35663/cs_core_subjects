/*
Maximum Rectangular Area in Histogram
    Find the largest rectangular area possible in a given histogram where the largest rectangle can 
    be made of a number of contiguous bars. Assume that all bars have width of 1 unit.

    Input Format
        In the function an integer vector representing height of the bars is passed.

    Output Format
        Return an integer representing the maximum possible area.


    Sample Input
        {6, 2, 5, 4, 5, 1, 6}
    Sample Output
        12 
*/

// Brute force:
class Solution {
    /* Function to find the indices of next smaller elements */
    findNSE(arr) {
        
        // Size of array
        let n = arr.length;
        
        // To store the answer
        let ans = new Array(n);
        
        // Stack 
        let st = [];
        
        // Start traversing from the back
        for(let i = n - 1; i >= 0; i--) {
            /* 
                Pop the elements in the stack until the stack is not empty and the top element is not 
                the smaller element 
            */
            while(st.length && arr[st[st.length - 1]] >= arr[i]){
                st.pop();
            }
            
            // Update the answer
            ans[i] = st.length ? st[st.length - 1] : n;
            
            /* Push the index of current element in the stack */
            st.push(i);
        }
        
        // Return the answer
        return ans;
    }
    
    /* Function to find the indices of previous smaller elements */
    findPSE(arr) {
        
        // Size of array
        let n = arr.length;
        
        // To store the answer
        let ans = new Array(n);
        
        // Stack 
        let st = [];
        
        // Traverse on the array
        for(let i = 0; i < n; i++) {
            /* 
                Pop the elements in the stack until the stack is not empty and the top elements is 
                not the smaller element 
            */
            while(st.length && arr[st[st.length - 1]] >= arr[i]){
                st.pop();
            }
            
            // Update the answer
            ans[i] = st.length ? st[st.length - 1] : -1;
            
            /* Push the index of current element in the stack */
            st.push(i);
        }
        
        // Return the answer
        return ans;
    }
    
    // Function to find the largest rectangle area
    largestRectangleArea(heights) {
        
        /* Determine the next and 
        previous smaller elements */
        let nse = this.findNSE(heights);
        let pse = this.findPSE(heights);
        
        // To store largest area
        let largestArea = 0;
        
        // To store current area
        let area = 0;
        
        // Traverse on the array
        for(let i = 0; i < heights.length; i++) {
            
            // Calculate current area
            area = heights[i] * (nse[i]-pse[i]-1);
            
            // Update largest area
            largestArea = Math.max(largestArea, area);
        }
        
        // Return largest area found
        return largestArea;
    }
}

// Example usage
const heights = [2, 1, 5, 6, 2, 3];

// Creating an instance of Solution class
const sol = new Solution();

// Function call to find the largest rectangle area
const ans = sol.largestRectangleArea(heights);

console.log("The largest rectangle area is:", ans);