#include <iostream>
#include <functional>

void save_with_free_function(const std::string& file_name)
{
    std::cout << "自由函数" << std::endl;

}

class FileSave{
    private:
        /* data */
    public:
    FileSave(/* args */)=default;
    ~FileSave() = default; // 使用编译器生成的默认析构函数
    void save_with_member_function(const std::string & file_name)
    {
        std::cout << "成员函数" << std::endl;
        };
};

int main()
{
    FileSave file_save;

    //lambdaFileSave
    auto save_with_lambda_function = [](const std::string& file_name) -> void{
        std::cout << "lambda函数" << std::endl;
    };


    // save_with_free_function("file_name");
    // file_save.save_with_member_function("file_name");
    // save_with_lambda_function("file_name");

    std::function<void(const std::string& )> save1 = save_with_free_function;
    std::function<void(const std::string& )> save2 = save_with_lambda_function;
    std::function<void(const std::string& )> save3 = std::bind(&FileSave::save_with_member_function,
    &file_save, std::placeholders::_1);

    save1("file_name");
    save2("file_name");
    save3("file_name");

    return 0;

}

