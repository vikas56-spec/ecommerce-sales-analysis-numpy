#E-commerce Sales Analysis
import numpy as np

sales = np.array([
    [120, 150, 180, 200],
    [80,  90,  75,  110],
    [200, 220, 190, 250],
    [50,  60,  70,  65],
    [160, 140, 180, 190],
    [100, 120, 130, 150]
])
total_sales_of_every_product=np.sum(sales,axis=1)#calculates total sale of every product.
average_every_product=np.nanmean(sales,axis=1)# calculates the average monthly sales of every product.
monthly_sales=np.sum(sales,axis=0)# calculates sales of every month.
higest_sales_month=np.argmax(monthly_sales)#provides the index of that months in which we crossed higest sales.
average=np.mean(sales,axis=1)#calculates average
average_over_150=average[average>150]# filters the monthly sales over 150.
average_below_100=average[average<100]# counts sales blow 100 per month.
count=len(average_below_100)#counts number of sales blow 100 per month.
higest_sales=np.argmax(total_sales_of_every_product)# provides the higest selled products index.
average_monthly_sales=np.mean(monthly_sales)# calculates Overall average monthly sales.
total_sales_above400_120_average=(total_sales_of_every_product > 400) & (average_every_product > 120)# calculates total sales above 400 and average above

print("total_sales_of_every_product",total_sales_of_every_product)
print("average_every_product:",average_every_product)
print("monthly_sales:",monthly_sales)
print("higest_sales_month:",higest_sales_month)
print("average:",average)
print("average_over_150:",average_over_150)
print("average_below_100:",average_below_100)
print("count_blow_100:",count)
print("higest_sales:",higest_sales)
print("average_monthly_sales:",average_monthly_sales)
print("total_sales_above_400_average_above_120:",total_sales_above400_120_average)