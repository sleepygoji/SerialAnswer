import src.link as l
import src.misson*
port = "/dev/pts/1"#只是这一次的
start=3



def main():
    l.seq=start
    l.openport(port)
    try:
        plate=misson.readname()
        print("星图号:",plate["xingtu"])
        print("第一路:",plate["first"])
        print("速度:",plate["speed"])
        print("合限:",plate["light_request"])
    finally:
        l.closeport()

