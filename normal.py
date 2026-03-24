# class Message:
#     def __init__(self,sender,contect):
#         self.sender=sender
#         self.contect=contect 

# class ChatRoom:
#     def __init__(self):
#         self.users=[]
#         self.message=[]

#     def join(self,user):
#         self.users.append(user)
#         print(f"{user.name} join the group")      
    
#     def leave(self,user):
#         self.users.remove(user)
#         print(f"{user.name} leave the group")

#     def add_message(self,new_message):
#         self.message.append(new_message) 
    
#     def chat_history(self):
#         print("\n-----chat History-----")
#         for msg in self.message:
#             print(f"{msg.sender.name}:{msg.contect}")  

# class user:
#     def __init__(self,name):
#         self.name=name 

#     def send_message(self,ChatRoom,text):
#         msg=Message(self,text)
#         ChatRoom.add_message(msg)

# name1=input("Enter the user name: ")
# name2=input("Enter thr content: ")

# user1=user(name1)
# user2=user(name2)

# chat=ChatRoom() 

# chat.join(user1)
# chat.join(user2)

# user1.send_message(chat,"Hello")
# user2.send_message(chat,"Hii")

# chat.chat_history()
# chat.leave(user1)









        
    
    











 




