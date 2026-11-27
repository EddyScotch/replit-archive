/**
 * Lecture 2: A Little Programming
 * Aug 27, 2021
 */
 class Main {
  public static void main(String[] args) {
    System.out.println("Hello world!");
  }
}


/** Plan & Think Recursively (trace 1 level), trust induction */
 
/** Iteration */
// This:
 int k1 = k;
 while (k1 < x){
 	if (x % k1 == 0)
 		return true;
 	k1 += 1;
 }
 return false;
 
// is equivalent to this:
 for (int k1 = 1; k1 < x; k1 += 1){
 	if (x % k1 == 0)
 		return true;
 }
 return false;
 
/** Floating-point operations yield approximations.
 *  ex. (int) Math.round(Math.sqrt(x)) rounds the sqrt value
 *  Main point: 