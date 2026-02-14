from playwright.sync_api import sync_playwright
import re
import time

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        print("Navigating to LinkedIn login page...")
        page.goto("https://www.linkedin.com/login")
        
        try:
            print("Attempting automatic login...")
            page.fill('input[id="username"]', 'PUT-YOUR-LOGIN')
            page.fill('input[id="password"]', "PUT-YOUR-PASSWORD")
            page.click('button[type="submit"]')
            print("Login credentials submitted.")
        except Exception as e:
            print(f"Auto-login failed: {e}. Please log in manually.")

        print("Please verify you are logged in (handle any CAPTCHA/2FA if needed).")
        input("Press Enter AFTER you are successfully logged in and can see your feed...")

        print("Navigating to recent activity page...")
        page.goto("https://www.linkedin.com/in/PUT-YOUR-PAGE-ID/recent-activity/all/")
        time.sleep(5)  # Wait for page to load

        deleted_count = 0
        
        while True:
            # Get all post containers
            posts = page.locator("div.feed-shared-update-v2").all()
            
            if not posts:
                print("No posts found on the page.")
                break
            
            for post in posts:
                try:
                    # Find and click the 'More' button (three dots)
                    # Use the class selector found in HTML dump
                    more_button = post.locator(".feed-shared-control-menu__trigger")
                    if more_button.count() > 0:
                        more_button.first.click()
                        time.sleep(1)

                        # Find and click the 'Delete' button in the dropdown
                        # Try matching "Supprimer" (French) or "Delete"
                        dropdown_items = page.locator("div.artdeco-dropdown__content li")
                        delete_button = dropdown_items.filter(has_text=re.compile("Supprimer|Delete", re.IGNORECASE))
                        
                        if delete_button.count() > 0:
                            print(f"Found delete option: {delete_button.first.inner_text()}")
                            delete_button.first.click()
                            time.sleep(1)
                            
                            # Confirm deletion in the modal
                            # Button usually has 'Supprimer' text and is primary
                            confirm_button = page.locator("button.artdeco-button--primary").filter(has_text=re.compile("Supprimer|Delete", re.IGNORECASE))
                            if confirm_button.count() > 0:
                                confirm_button.first.click()
                                print(f"Deleted post {deleted_count + 1}")
                                deleted_count += 1
                                time.sleep(3) # Wait for deletion to process and list to update
                            else:
                                print("Confirmation button not found.")
                                page.keyboard.press("Escape")
                        else:
                            # print(f"Delete option not found. Available options: {dropdown_items.all_inner_texts()}")
                            # Close the menu 
                            page.keyboard.press("Escape") 
                    else:
                        # Post might not have a menu (e.g. some activity types)
                        pass

                except Exception as e:
                    print(f"Error processing a post: {e}")
            
            # Scroll down to load more posts
            print("Scrolling down to load more posts...")
            page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            time.sleep(3)
            
            # Check if we reached the bottom or no more posts are loading
            new_posts = page.locator("div.feed-shared-update-v2").count()
            if new_posts == len(posts):
                print("No new posts loaded after scrolling.")
                break

        print(f"Finished. Total posts deleted: {deleted_count}")
        browser.close()

if __name__ == "__main__":
    run()
