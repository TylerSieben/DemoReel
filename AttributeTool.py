##HOW TO USE -----------

#This tool will let you hide and lock specific attributes you pick to improve workflow. Need to hide all translations on your spine controls, or scale on everything. This tool is for you.
#can be used on any file or object to test functonality. Simple test spawn in multiple meshes of your choice. Click on however many you desire and run the script.
#When the script is run a GUI window will appear will a list of each sleceted object, and its attributes, from here you have a simple window that will hide and lock wichever you choose.

#---------------------------
import maya.cmds as cmds

#main attributes u lock and hide while rigging
ATTRS = [
    "translateX", "translateY", "translateZ",
    "rotateX", "rotateY", "rotateZ",
    "scaleX", "scaleY", "scaleZ",
    "visibility"
]

WINDOW = "channelToggleWin"
CONTENT = "channelToggleContent"

#Checks if attribute is visible and locked

def is_shown(attr):
    return bool(cmds.getAttr(attr, keyable=True) or
                cmds.getAttr(attr, channelBox=True))

#shows/ hides & locks/ unlocks attr
def toggle(attr, btn):
    state = not is_shown(attr)   #switch states

    try:
        cmds.setAttr(attr, lock=False)
        cmds.setAttr(attr, keyable=state, channelBox=state)     #Show/hide
        cmds.setAttr(attr, lock=not state)                      #lock/unlock
        cmds.button(btn, edit=True, label="On" if state else "Off") #button state change
    except:
        cmds.warning("Could not toggle " + attr)

#Makes the on off buttons
def make_toggle(attr):
    btn = cmds.button(label="On" if is_shown(attr) else "Off")
    cmds.button(btn, edit=True,
                command=lambda *a: toggle(attr, btn))
    return btn

# Builds atrribute list of the seleected object
def fill_content(*args):
    cmds.setParent(CONTENT)

    for child in cmds.columnLayout(CONTENT, query=True,     #Clears old list before new one for new obj
                                   childArray=True) or []:
        cmds.deleteUI(child)

    selection = cmds.ls(selection=True) or []


    if not selection:
        cmds.text(label="Select an object.") #tells user to selection object
        return

    for obj in selection:     #Allows for multiple object to be in window
        cmds.frameLayout(label=obj, collapsable=True)
        cmds.columnLayout(adjustableColumn=True)

        for attr in ATTRS:
            if cmds.attributeQuery(attr, node=obj, exists=True):
                full_attr = "{}.{}".format(obj, attr)

     #Creates row for attribute, name and button
                cmds.rowLayout(numberOfColumns=2,
                               adjustableColumn=2,
                               columnWidth2=(150, 100))
                cmds.text(label=attr, align="left")
                make_toggle(full_attr)
                cmds.setParent("..")

        cmds.setParent("..")
        cmds.setParent("..")

#GUI window build
def build_window(*args):
    if cmds.window(WINDOW, exists=True):
        cmds.deleteUI(WINDOW)  #removes ansd reopen window if ran again

#Creation and lapyout of GUI window
    cmds.window(WINDOW, title="Channel Box Toggle",
                widthHeight=(300, 480), sizeable=True)

    cmds.columnLayout(adjustableColumn=True)
    cmds.scrollLayout(childResizable=True, height=440)
    cmds.columnLayout(CONTENT, adjustableColumn=True)

    fill_content()
    cmds.showWindow(WINDOW)
    cmds.scriptJob(event=["SelectionChanged", fill_content],  #refreshlist to new object selected
                   parent=WINDOW)


build_window()
