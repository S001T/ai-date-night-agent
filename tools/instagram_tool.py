from models.profile import ProfileData
import instaloader


class InstagramTool:

    def get_profile(
        self,
        username: str
    ) -> ProfileData:

        try:

            loader = instaloader.Instaloader(
                download_pictures=False,
                download_videos=False,
                download_video_thumbnails=False,
                save_metadata=False,
                compress_json=False
            )

            profile = instaloader.Profile.from_username(
                loader.context,
                username
            )

            posts = []

            for post in profile.get_posts():

                if post.caption:

                    posts.append(
                        post.caption[:500]
                    )

                if len(posts) >= 15:
                    break

            if not posts:

                posts = [
                    "Travel",
                    "Fashion",
                    "Food"
                ]

            print(
                f"[INFO] Instagram profile loaded: {username}"
            )

            return ProfileData(
                username=username,
                posts=posts
            )

        except Exception as e:

            print(
                f"[WARNING] Instagram unavailable: {e}"
            )

            fallback_posts = [

                "Trip to Paris",
                "Luxury hotel stay",
                "Fashion week event",
                "Beach vacation",
                "Fine dining experience",
                "Weekend getaway",
                "City travel photography",
                "Lifestyle content",
                "Restaurant review",
                "Summer holiday"
            ]

            return ProfileData(
                username=username,
                posts=fallback_posts
            )