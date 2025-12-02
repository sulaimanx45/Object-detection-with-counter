from utils.video_process import VideoProcessor
from utils.args_parse import args_parse

def main():
    args=args_parse()
    dt=VideoProcessor(model_path=args.model,line_y=args.line_y,line_x_start=args.line_x_start,line_x_end=args.line_x_end)
    dt.video_detect(args.video)

if __name__== "__main__":
    main()
