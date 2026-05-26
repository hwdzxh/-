import streamlit as st

# 页面设置
st.set_page_config(
    page_title="🏋️ 测起噻",
    page_icon="🏋️"
)

# 标题
st.title("🏋️ 测起噻")

st.write("输入体重和深蹲1RM，计算你的力量水平")

# 输入框
user_weight = st.number_input(
    "请输入你的体重（kg）",
    min_value=1.0,
    step=0.5
)

user_squat_max = st.number_input(
    "请输入你目前的深蹲1RM（kg）",
    min_value=1.0,
    step=0.5
)

# 按钮
if st.button("开始计算"):

    # 深蹲倍数
    proportion = (
        user_squat_max /
        user_weight
    )

    # 目标深蹲
    squat15 = user_weight * 1.5
    squat20 = user_weight * 2.0

    # 力量等级
    if proportion < 1.2:
        level = "基础"
        advice = "建议优先提升下肢力量。"

    elif proportion < 1.5:
        level = "一般"
        advice = "力量还不错，可以继续进步。"

    elif proportion < 2.0:
        level = "强壮"
        advice = "已经具备较强下肢力量。"

    else:
        level = "优秀"
        advice = "非常优秀的相对力量水平。"

    # 输出结果
    st.success(
        f"你目前深蹲是体重的 "
        f"{proportion:.2f} 倍"
    )

    st.info(
        f"1.5倍体重深蹲目标："
        f"{squat15:.1f} kg"
    )

    st.info(
        f"2倍体重深蹲目标："
        f"{squat20:.1f} kg"
    )

    st.subheader("力量等级")

    st.write(f"等级：{level}")

    st.write(advice)