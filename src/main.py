import src.link as l
from src.mission import readname
port = "/dev/pts/1"#只是这一次的
start=3



def main():
    l.seq=start
    l.openport(port)
    try:
        plate=readname()
        print("星图号:",plate["xingtu"])
        print("第一路:",plate["first"])
        print("速度:",plate["speed"])
        print("合限:",plate["light_request"])
    finally:
        l.closeport()
 if __name__=="__main__":
        main()
