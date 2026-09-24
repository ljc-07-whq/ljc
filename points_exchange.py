# 积分兑换小程序

# 物品与所需积分
items = {
    "铅笔": 1,
    "橡皮": 2,
    "作业本": 3,
    "文具盒": 5
}


def show_menu(points):
    """显示可以兑换的物品"""
    print("\n===== 当前可兑换物品 =====")
    for name, cost in items.items():
        if cost <= points:
            print(f"  {name}：{cost} 积分")
    print("===========================")


def exchange(points):
    """执行一次兑换"""
    show_menu(points)

    choice = input("请输入要兑换的物品名称（输入 q 退出）：").strip()
    if choice.lower() == 'q':
        return points, False

    if choice not in items:
        print("❌ 没有这个物品，请重新选择。")
        return points, True

    cost = items[choice]
    if points < cost:
        print(f"❌ 积分不足！兑换 {choice} 需要 {cost} 积分，你只有 {points} 积分。")
        return points, True

    points -= cost
    print(f"✅ 兑换成功！你用 {cost} 积分兑换了 {choice}，剩余积分：{points}")
    return points, True


def main():
    points = int(input("请输入你的校园积分："))
    print(f"你当前共有 {points} 积分。")

    continue_flag = True
    while continue_flag:
        if points <= 0:
            print("\n积分已用完，无法继续兑换。再见！")
            break

        # 先展示一次可兑换物品
        show_menu(points)

        # 询问是否继续
        ans = input("是否继续兑换？(y/n)：").strip().lower()
        if ans == 'y':
            points, continue_flag = exchange(points)
        else:
            print(f"\n感谢使用！你最终剩余 {points} 积分。再见！")
            break


if __name__ == "__main__":
    main()
