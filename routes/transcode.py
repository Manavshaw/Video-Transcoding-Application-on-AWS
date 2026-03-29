from fastapi import APIRouter, Depends, HTTPException
import boto3, os, subprocess, uuid
from security import verify_token
from utils import get_parameter

router = APIRouter()

s3 = boto3.client("s3", region_name="ap-southeast-2")
dynamodb = boto3.resource("dynamodb", region_name="ap-southeast-2")

BUCKET = get_parameter("/n12555835/app/s3_bucket")
TABLE_NAME = get_parameter("/n12555835/app/dynamo_table")
table = dynamodb.Table(TABLE_NAME)


@router.post("/transcode/{video_id}")
def transcode_video(video_id: str, user=Depends(verify_token)):
    try:
        # Lookup metadata
        resp = table.get_item(Key={"video_id": video_id})
        if "Item" not in resp:
            raise HTTPException(status_code=404, detail="Video not found")

        item = resp["Item"]
        if item["owner"] != user["username"]:
            raise HTTPException(status_code=403, detail="Not your video")

        input_key = item["s3_key"]
        output_key = f"outputs/{user['username']}/{video_id}_out.mp4"

        # Download raw video from S3
        input_path = f"/tmp/{video_id}.mp4"
        output_path = f"/tmp/{video_id}_out.mp4"
        s3.download_file(BUCKET, input_key, input_path)

        # Run ffmpeg
        subprocess.run([
            "ffmpeg", "-y",
            "-i", input_path,
            "-c:v", "libx264", "-preset", "ultrafast",
            output_path
        ], check=True)

        # Upload transcoded output
        s3.upload_file(output_path, BUCKET, output_key)

        # Update DynamoDB
        table.update_item(
            Key={"video_id": video_id},
            UpdateExpression="SET #s = :s, output_key = :o",
            ExpressionAttributeNames={"#s": "status"},
            ExpressionAttributeValues={":s": "transcoded", ":o": output_key}
        )

        return {"message": "Transcoding complete", "output_key": output_key}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
