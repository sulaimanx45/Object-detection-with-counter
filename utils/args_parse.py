import argparse

def args_parse():
    parser=argparse.ArgumentParser(prog='Object Counter', description='Count cars that cross the line')

    parser.add_argument('--video', type=str, required=True, help='Enter video path')
    parser.add_argument('--model', type=str, default="weights/yolo11l.pt", help='Enter model path')
    parser.add_argument('--line_y', type=int, default=350, help='Enter y coordinate of counting line')
    parser.add_argument('--line_x_start', type=int,default=350, help='Enter starting x coordinate of counting line')
    parser.add_argument('--line_x_end', type=int,default=500, help='Enter ending x coordinate of counting line')

    return parser.parse_args()