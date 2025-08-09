import json
import os

def create_meeting_patterns():
    """
    分析日常会议模式并存储到本地文档
    """
    meeting_patterns = [
        {
            "id": "daily_standup",
            "name": "每日站会",
            "description": "团队成员每日快速同步工作进度和遇到的问题",
            "typical_duration": "15-30分钟",
            "participants": "3-8人",
            "key_topics": ["昨日完成", "今日计划", "遇到的阻碍"]
        },
        {
            "id": "project_review",
            "name": "项目评审会",
            "description": "对项目进展进行阶段性评审和讨论",
            "typical_duration": "60-90分钟",
            "participants": "5-12人",
            "key_topics": ["项目进度", "风险评估", "资源分配", "下一步计划"]
        },
        {
            "id": "brainstorming",
            "name": "头脑风暴会",
            "description": "团队集思广益，讨论新想法和解决方案",
            "typical_duration": "45-60分钟",
            "participants": "4-10人",
            "key_topics": ["问题分析", "创意提出", "方案讨论", "可行性评估"]
        },
        {
            "id": "client_meeting",
            "name": "客户会议",
            "description": "与客户进行需求讨论、方案展示或项目汇报",
            "typical_duration": "60-120分钟",
            "participants": "3-8人",
            "key_topics": ["需求确认", "方案展示", "问题解答", "后续安排"]
        },
        {
            "id": "technical_discussion",
            "name": "技术讨论会",
            "description": "技术团队讨论技术方案、架构设计或技术难题",
            "typical_duration": "45-90分钟",
            "participants": "3-8人",
            "key_topics": ["技术方案", "架构设计", "技术选型", "实现细节"]
        },
        {
            "id": "planning_meeting",
            "name": "规划会议",
            "description": "制定项目计划、目标设定或战略规划",
            "typical_duration": "90-180分钟",
            "participants": "5-15人",
            "key_topics": ["目标设定", "计划制定", "资源分配", "时间安排"]
        },
        {
            "id": "retrospective",
            "name": "回顾会议",
            "description": "项目结束后进行经验总结和教训学习",
            "typical_duration": "60-90分钟",
            "participants": "4-10人",
            "key_topics": ["成功经验", "问题分析", "改进建议", "行动计划"]
        },
        {
            "id": "training_session",
            "name": "培训会议",
            "description": "团队成员技能培训或知识分享",
            "typical_duration": "60-120分钟",
            "participants": "5-20人",
            "key_topics": ["知识讲解", "技能演示", "互动讨论", "实践练习"]
        }
    ]
    
    # 创建会议内容文件夹
    os.makedirs("meeting_content", exist_ok=True)
    
    # 保存会议模式到JSON文件
    with open("meeting_content/meeting_patterns.json", "w", encoding="utf-8") as f:
        json.dump(meeting_patterns, f, ensure_ascii=False, indent=2)
    
    print("✅ 会议模式已保存到 meeting_content/meeting_patterns.json")
    print(f"📊 共定义了 {len(meeting_patterns)} 种会议模式")
    
    return meeting_patterns

if __name__ == "__main__":
    patterns = create_meeting_patterns()
    print("\n📋 会议模式列表：")
    for pattern in patterns:
        print(f"  - {pattern['name']}: {pattern['description']}") 