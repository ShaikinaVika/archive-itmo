public class Laba1 {
	public static void main(String[] args) {
		short[] w = new short[10];
		for(int i=0; i<10; i++) {
			w[i] = (short) (i * 2 + 1);
			}
		float[] x = new float[18];
		for (int i = 0; i < x.length; i++) {
    			x[i] = ((float)(Math.random() * 19) - 15);
			}
		float z[][] = new float[10][18];
		for(int i=0; i<10; i++) {
			for(int j=0; j<18; j++) {
				/*z[i][j] = switch (w[i]) {
    					case 17 -> count1(x[j]);
					case 1,3,5,7,9 -> count2(x[j]);
    					default -> count3(x[j]);
					};*/
				switch (w[i]) {
    					case 17: z[i][j] = count1(x[j]);
						//break;
					case 1,3,5,7,9: z[i][j] = count2(x[j]);
						//break;
    					default: z[i][j] = count3(x[j]);
						//break;
					};
				}
			}
		showResult(z);
	}
	public static float count1(float i) {
		return (float)Math.pow(Math.tan(Math.asin((i-5.5f)/19)), Math.tan(Math.pow(1./2.*i,3))/2);
	}
	public static float count2(float i) {
		return (float)Math.cbrt(Math.pow(i/(i-3),2));
	}
	public static float count3(float i) {
		return (float)Math.pow(2*(Math.pow(Math.asin(2./3.*(i-5.5f)/19),3)),3);
	}
	public static void showResult(float[][] z) {
		for(int i=0; i<10; i++) {
			for(int j=0; j<18; j++) {
				System.out.print(String.format("%8.4f", z[i][j]));
				System.out.print(" ");
			}
			System.out.println();
		}
	}
}
