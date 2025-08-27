
package mathpackage;

public class Calculator {
    public double add(double a, double b) {
        return a + b;
    }

    public double subtract(double a, double b) {
        return a - b;
    }

    public double multiply(double a, double b) {
        return a * b;
    }

    public double divide(double a, double b) {
        if (b == 0) {
            System.out.println("Cannot divide by zero.");
            return 0
        }
        return a / b;
    }
}


public class Geometry {
    public double rectangleArea(double length, double width) {
        return length * width;
    }

    public double rectanglePerimeter(double length, double width) {
        return 2 * (length + width);
    }

    public double triangleArea(double base, double height) {
        return 0.5 * base * height;
    }	 	  	 	  	   	  	  	      	  	       	 	

    public double trianglePerimeter(double side1, double side2, double side3) {
        return side1 + side2 + side3;
    }

    public double circleArea(double radius) {
        return 3.14 * radius * radius;
    }

    public double circleCircumference(double radius) {
        return 2 * 3.14 * radius;
    }
}
