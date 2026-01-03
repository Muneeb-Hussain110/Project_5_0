test_dict   ={"A":"Apple","B":"25","C":"Car"}

#2nd element using keys()
("2nd key using keys ()  :", list(test_dict.keys())[1])

test_dict1={"D":"Dog"}
print(test_dict)
test_dict.update(test_dict1)
print("after u8pdating the value ",test_dict)
test_dict.update(E="Elephant")
print(test_dict)


dict={'m':700, 'n':100,'t':500}
print("before update",dict)
key='m'
if key in dict.keys():
    print("key exist,  ",end=" ")
    dict.update({'m':600})
    print("value updated =",600)
    print("after update",dict)
else:
    print("Not Exist")

dict= {'m':700,'n': 100, 't':500}

#SET
var={"hello","to","set"}
print(type(var))

secondset=set([1,2,34,45])
secondset.ad("d")

f_set=frozenset([3,4,5,6])   