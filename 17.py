#recursive binary
def BSOP(list,key,start,end):
    #base case
    if start>end:
        return -1;
    mid=(start+end)//2;
    if list[mid]==key:
        return mid;
    elif list[mid]>key:
    