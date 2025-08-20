#gui buildins
from tkinter import *
from tkinter import messagebox
from tkinter import filedialog  
from tkinter import simpledialog
#class buildins 
from datetime import date, datetime
#others
import os
#debug
import sys

window = Tk()
window.geometry('650x520')
window.title('hi my first gui!')
icon = PhotoImage(file='/Users/helloworld/Desktop/Python/pics/ashe.jpg') 
window.iconphoto(True, icon)
window.config(background="#e7a2e7")

photo1=PhotoImage(file='/Users/helloworld/Desktop/Python/pics/thomas-randby-npe-lux.png').subsample(10,10)
Label(window, 
              text='TO DO LIST \n'
              'BLESSED BY GODDESS LUX',
              font=('Arial', 30, 'bold'),
              fg='black',
            #   relief=RAISED,
              bd=10,
              bg='white',
              padx=15,#between the text and x bd(border)
              pady=15,
              image=photo1,
              compound='left').pack()


#our class of td list
doc_path = os.path.join(os.path.expanduser('~'), 'Documents')
todo_file = os.path.join(doc_path, 'todo.txt')

class Todo:
    def __init__(self,filepath = todo_file):
        self.tdlist= []
        self.filename = filepath
        self.load_prev_task() 
        self.resource_path()
        #self.list_task()


    # def greeting(self):
    #     print('''hello this is your to do list. 
    #   what you can do is type
    #   \'add\', 
    #   \'del\', 
    #   \'list\', 
    #   \'done\' or 
    #   \'edit\'
    #   \'clear\'
    #   \'filter\'
    #    \'exit\'
    #   to modify your great to do list. 
    #   let's go :)''')

    # def load_debug(self):
    #     messagebox.showinfo('info','====== debug info =====')
    #     messagebox.showinfo('info',f'1. {sys.argv[0]}\n 2. {__file__}')
#turn different paths to abs path for no crashing
    def resource_path(self):
        try:
            base_path = sys._MEIPASS
        except AttributeError:
            base_path = os.path.abspath(".")
        full_path = os.path.join(base_path, self.filename)

        messagebox.showinfo('info',f'===== debug print ===== \n 1 - relative path: {self.filename}\n 2 - full path being extracted: {full_path}')

        return full_path


    def load_prev_task(self):
                try:
                    with open(self.filename, 'r') as file:
                        for line in file:
                            parts = line.strip().split(' - ')
                            task_name = parts[0].split(':', 1)[1].strip()
                            date_info = parts[1].replace('created at', '').replace('done at', '').strip()
                            status = parts[2].strip().lower()
                            done_status = False if 'not done' in status else True
                            

                            task = {
                                'task': task_name,
                                'done': done_status,
                                'date': date_info
                            }
                            self.tdlist.append(task)

                except FileNotFoundError:
                    self.tdlist = []

    def save_task(self):
        with open(self.filename, 'w') as file: 
            for idx, tasks in enumerate(self.tdlist, 1):
                if tasks['done']:
                    status = 'it\'s done'
                    file.write(f"{idx}: {tasks['task']} - done at {tasks['date']} - {status}\n")
                else:
                    status = 'it\'s not done hurry up'
                    file.write(f"{idx}: {tasks['task']} - created at {tasks['date']} - {status}\n")


#load the list and mytextbox
def open_file():
    if not todo_app.tdlist:
        messagebox.showinfo('Info','No previous to do list found. Strating fresh!')
        with open(todo_file,'w') as file:
            pass
    else:
        mytextbox.config(font=('Times',15),state='normal')
        mytextbox.delete(1.0,END)
        for i,task in enumerate(todo_app.tdlist,1):
            if task['done']:
                status = 'it\'s done'
                mytextbox.insert(END,f'{i}: {task['task']} - done at {task['date']} - {status}\n')
            else:
                status = 'it\'s not done hurry up'
                mytextbox.insert(END,f'{i}: {task['task']} - created at {task['date']} - {status}\n')
        mytextbox.config(state = 'disabled')
    load_button.config(state='disabled')
    enable_frame()

load_button = Button(window,text='LOAD MY TO DO LIST',command=open_file)
load_button.pack(side=TOP)


textbox_frame = Frame(window)
textbox_frame.pack(fill=BOTH,expand=True,
                   padx=10,
                   pady=10)
mytextbox = Text(textbox_frame,
               font=('Arial',18),
                      width=30,
                      height=5,
               state='disabled')
mytextbox.pack(fill='both',expand=True)

#frame of list of buttons for list, exit...
buttons_frame=Frame(window)
buttons_frame.pack(pady=30,side=BOTTOM)

#methods for buttons
todo_app = Todo()

def add_td():
    user_add = simpledialog.askstring('Input','please add a thing you want to do:')
    if user_add:
        now = datetime.now()
        todo_app.tdlist.append({'task': user_add, 'done': False, 'date':now})
        todo_app.save_task()

        mytextbox.config(font=('Times',15),state='normal')
        idx = len(todo_app.tdlist)
        task = todo_app.tdlist[-1]
        mytextbox.insert(END,f'{idx}: {user_add} - created at {task['date']} - it\'s not done hurry up\n')
        mytextbox.config(state='disabled')


def del_td():
    ask_del=simpledialog.askstring('Input', 'pls enter the task index to delete the task from the to do list: ')
    idx = int(ask_del)-1
    if idx > len(todo_app.tdlist)-1 or not todo_app.tdlist:
        messagebox.showerror('Error',f'you only have {len(todo_app.tdlist)} items on the list, please try again.')
    else:
        deleted = todo_app.tdlist.pop(idx)
        todo_app.save_task()

        mytextbox.config(state='normal')
        mytextbox.delete(1.0,END)
        for i, task in enumerate(todo_app.tdlist,1):
            status = 'it\'s done' if task['done'] else 'it\'s not done hurry up'
            mytextbox.insert(END,f'{i}: {task['task']} - created at {task['date']} - {status}\n')
        messagebox.showinfo('deleted',f'[SUCCESS] TASK {deleted['task']} DELETED')

def done_td():
    idx_done = simpledialog.askinteger('INPUT','Please input the index of the thing youve done/undone: ')-1
    if idx_done < 0:
        messagebox.showerror('Error','please enter a valid index')
    elif not todo_app.tdlist:
        messagebox.showerror('Error',"you've got nothing on the list amigo")
        return
    elif idx_done > len(todo_app.tdlist) - 1:
        messagebox.showerror('Error',f'you only have {len(todo_app.tdlist)} items on the list, please try again.')
    elif todo_app.tdlist[idx_done]['done']:
        undone_or = messagebox.askquestion('ACTION TO BE CONFIRMED',f'are you sure to UNDONE {todo_app.tdlist[idx_done]['task']}?')
        if not undone_or:
            messagebox.showinfo('Info','You canceled the undone request')
        else:
            todo_app.tdlist[idx_done]['done'] = False
            now = datetime.now()
            todo_app.tdlist[idx_done]['date'] = now
            todo_app.save_task()

            mytextbox.config(state='normal')
            mytextbox.delete(1.0,END)
            for i, task in enumerate(todo_app.tdlist):
                if task['done']:
                    mytextbox.insert(END,f'{i+1}: {task['task']} - done at {now} - it\'s done\n')
                else:
                    mytextbox.insert(END,f'{i+1}: {task['task']} - created at {task['date']} - it\'s not done hurry up\n') 
            mytextbox.config(state='disabled')
            messagebox.showinfo('Undone Request Finished',f'[SUCCESS] TASK {todo_app.tdlist[idx_done]['task']} marked as undone')

    else:
        todo_app.tdlist[idx_done]['done'] = True
        now = datetime.now()
        todo_app.tdlist[idx_done]['date'] = now
        todo_app.save_task()

        mytextbox.config(state='normal')
        mytextbox.delete(1.0,END)
        for i, task in enumerate(todo_app.tdlist):
            if task['done']:
                mytextbox.insert(END,f'{i+1}: {task['task']} - done at {now} - it\'s done\n')
            else:
                mytextbox.insert(END,f'{i+1}: {task['task']} - creasted at {task['date']} - it\'s not done hurry up\n')
        mytextbox.config(state='disabled')
        messagebox.showinfo('Done Request Finished',f'WELL DONE! You have done {todo_app.tdlist[idx_done]['task']}, keep at it!')

def filter_td():
    ans = simpledialog.askstring('INPUT','what type of task you want me to show up?\n DONE/UNDONE').strip().lower()

    if ans =='done':
        mytextbox.config(state='normal')
        mytextbox.delete(1.0,END)
        mytextbox.insert(END,'👍COMPLETED TASKS\n')
        found = False
        for task in todo_app.tdlist:
            if task['done']:
                mytextbox.insert(END,f'{task['task']} completed at: {task['date']}\n')
                found = True
        if found:
            mytextbox.insert(END, '\n😊GOOD JOB BUD!')
        else:
            messagebox.showinfo('NONE','no done task found')
        mytextbox.config(state='disabled')
            

    elif ans =='undone':
        mytextbox.config(state='normal')
        mytextbox.delete(1.0,END)
        mytextbox.insert(END,'😭TASKS TO BE COMPLETED\n')
        found = False
        for task in todo_app.tdlist:
            if not task['done']:
                mytextbox.insert(END,f"{task['task']} created at: {task['date']}\n")
                found = True
        if not found:
            messagebox.showinfo('NONE','no undone task found')
        mytextbox.config(state='disabled')

    else:
        messagebox.showerror('Invalid Input','please enter done/undone')

def reload_td():
    mytextbox.config(state='normal')
    mytextbox.delete(1.0,END)
    for i,task in enumerate(todo_app.tdlist):
        if task['done']:
            mytextbox.insert(END,f'{i+1}: {task['task']} - done at {task['date']} - it\'s done\n')
        else:
            mytextbox.insert(END,f'{i+1}: {task['task']} - created at {task['date']} - it\'s not done hurry up\n')
    mytextbox.config(state='disabled')


def clear_td():
    ans = messagebox.askyesno('⚠️ALERT!','This action is INEVITABLE!\nAre you sure to DELETE ALL THE TASKS? ')
    if ans:
        mytextbox.config(state='normal')
        mytextbox.delete(1.0,END)
        todo_app.tdlist.clear()
        todo_app.save_task()
        mytextbox.config(state='disabled')
        messagebox.showinfo('CLEARED','All tasks removed. Starting fresh!')
    else:
        return

def edit_td():
    i_edit = simpledialog.askinteger('INPUT','Please input the idex of task that you want to modify: ')
    if i_edit == None:
        return
    elif i_edit > len(todo_app.tdlist) or i_edit < 1:
        messagebox.showerror('Error','please input a valid index')
    else:
        modified_task = simpledialog.askstring('INPUT','Please declare the modified version of current task: ')
        if modified_task == None:
            return
        else:
            todo_app.tdlist[i_edit-1]['task'] = modified_task
            todo_app.tdlist[i_edit-1]['date'] = datetime.now()
            todo_app.tdlist[i_edit-1]['done'] = False
            todo_app.save_task()

        mytextbox.config(state='normal')
        mytextbox.delete(1.0,END)
        for i,task in enumerate (todo_app.tdlist):
            if task['done']:
                mytextbox.insert(END,f'{i+1}: {task['task']} - done at {task['date']} - it\'s done\n')
            else:
                mytextbox.insert(END,f'{i+1}: {task['task']} - created at {task['date']} - it\'s not done hurry up\n')
        mytextbox.config(state='disabled')
        messagebox.showinfo('TASK UPDATED',f'[SUCCESS] Task {i_edit} has been modified to {modified_task}')


#buttons and buttons frame should be together!
#buttons inside the frame
add_button = Button(buttons_frame,text='ADD',command=add_td).pack(side=LEFT)
del_button = Button(buttons_frame,text='DELETE',command=del_td).pack(side=LEFT)
reload_button = Button(buttons_frame,text='RELOAD',command=reload_td).pack(side=LEFT)
done_button = Button(buttons_frame,text='DONE/UNDONE',command=done_td).pack(side=LEFT)
edit_button = Button(buttons_frame,text='EDIT',command=edit_td).pack(side=LEFT)
clear_button = Button(buttons_frame,text='CLEAR',command=clear_td).pack(side=LEFT)
filter_button = Button(buttons_frame,text='FILTER',command=filter_td).pack(side=LEFT)
exit_button = Button(buttons_frame,text='EXIT',command=window.destroy).pack(side=LEFT)

#enable and disable the frame
button_on = False
def disable_frame():
    global button_on
    button_on = False
    if not button_on:
        for widget in buttons_frame.winfo_children():
            widget.config(state='disabled')
def enable_frame():
    global button_on
    button_on = True
    if button_on:
        for widget in buttons_frame.winfo_children():
            widget.config(state='normal')
disable_frame()


window.mainloop() 