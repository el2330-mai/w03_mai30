 #  การเรียงลำดับ
score = [12,13,14,15,18,18,18] #   ต้นบับ
score_copy = score.copy()
#score_copy.sort()#น้อยไปหามาก
score_copy.sort()
#print(score_copy)
     #การหาตำแหน่งที่ต้องการ
#if 12 in score_copy:
 #   position = score_copy.index(12)
  #  print("อยู่นี่ ที่ index = ", position)

    #การนับจำนวนช้ำหาหาหาหาหาหาหาหาหาาาาหาหหาหาหาหาหาหา
count_18 = score_copy.count(18)
print(count_18)

numbers = [1,2,3,4,5,6,7,8,9]
num_copy= numbers.copy()
numbers.reverse()
num_copy.sort(reverse= True)
print(id(numbers))
print(id(num_copy))
